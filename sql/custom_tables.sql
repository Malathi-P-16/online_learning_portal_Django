-- Custom app tables (learning_*)
-- Note: Django also creates auth/admin/session tables via migrations.

CREATE TABLE learning_course (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(200) NOT NULL,
  description LONGTEXT NOT NULL,
  instructor VARCHAR(120) NOT NULL,
  created_at DATETIME(6) NOT NULL
);

CREATE TABLE learning_lesson (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  course_id BIGINT NOT NULL,
  title VARCHAR(200) NOT NULL,
  content LONGTEXT NOT NULL,
  `order` INT UNSIGNED NOT NULL DEFAULT 1,
  CONSTRAINT fk_lesson_course
    FOREIGN KEY (course_id) REFERENCES learning_course(id)
    ON DELETE CASCADE
);

CREATE TABLE learning_enrollment (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id BIGINT NOT NULL,
  course_id BIGINT NOT NULL,
  enrolled_at DATETIME(6) NOT NULL,
  UNIQUE KEY uniq_user_course (user_id, course_id),
  CONSTRAINT fk_enroll_user
    FOREIGN KEY (user_id) REFERENCES auth_user(id)
    ON DELETE CASCADE,
  CONSTRAINT fk_enroll_course
    FOREIGN KEY (course_id) REFERENCES learning_course(id)
    ON DELETE CASCADE
);
