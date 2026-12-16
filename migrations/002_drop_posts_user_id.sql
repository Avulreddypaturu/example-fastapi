ALTER TABLE fastapi.posts
    DROP CONSTRAINT IF EXISTS fk_posts_user_id;

ALTER TABLE fastapi.posts
    DROP COLUMN IF EXISTS user_id;
