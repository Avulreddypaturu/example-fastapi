from fastapi import Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session

from app.routers import oauth2
from .. import model, database, schemas


router = APIRouter(
    prefix="/vote", 
    tags=['Votes']
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(vote: schemas.Vote, response: Response, db: Session = Depends(database.get_db), current_user: model.User = Depends(oauth2.get_current_user)):
    if vote.dir not in (0, 1):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid vote direction. Must be 0 or 1.")

    post = db.query(model.Post).filter(model.Post.id == vote.post_id).first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {vote.post_id} does not exist")

    vote_query = db.query(model.Vote).filter(
        model.Vote.post_id == vote.post_id,
        model.Vote.user_id == current_user.id,
    )
    found_vote = vote_query.first()

    if vote.dir == 1:
        if found_vote:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"User {current_user.id} has already voted on post {vote.post_id}",
            )
        db.add(model.Vote(post_id=vote.post_id, user_id=current_user.id))
        db.commit()
        return {"message": "Successfully added vote"}

    if found_vote is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {current_user.id} has not voted on post {vote.post_id}",
        )

    vote_query.delete(synchronize_session=False)
    db.commit()
    response.status_code = status.HTTP_200_OK
    return {"message": "Successfully removed vote"}