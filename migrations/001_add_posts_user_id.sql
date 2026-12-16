ALTER TABLE fastapi.posts
    ADD COLUMN IF NOT EXISTS user_id INTEGER;

ALTER TABLE fastapi.posts
    ADD CONSTRAINT fk_posts_user_id
    FOREIGN KEY (user_id) REFERENCES fastapi.users (id)
    ON DELETE CASCADE;
