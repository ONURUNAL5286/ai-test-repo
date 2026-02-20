Your implementation of a simple 2D ping pong game using Pygame has a good start, but there are several areas for improvement regarding best practices, error handling, and completing the game mechanics. Below is a review of the code you provided along with recommendations:

### Review and Suggestions

1. **Complete the Update Function**:
   The `update_ball()` function is incomplete. You should implement the bounce logic for the paddles and the floor/ceiling properly. Here's an example of how to handle ball collisions with paddles and walls:

   ```python
   def update_ball():
       global ball_vel  # Use the global variable
       ball_pos[0] += ball_vel[0]
       ball_pos[1] += ball_vel[1]

       # Bounce off top and bottom
       if ball_pos[1] <= BALL_RADIUS or ball_pos[1] >= HEIGHT - BALL_RADIUS:
           ball_vel[1] = -ball_vel[1]

       # Bounce off paddles
       if (left_paddle_pos[0] < ball_pos[0] < left_paddle_pos[0] + PADDLE_WIDTH and 
           left_paddle_pos[1] < ball_pos[1] < left_paddle_pos[1] + PADDLE_HEIGHT) or \
              (right_paddle_pos[0] < ball_pos[0] < right_paddle_pos[0] + PADDLE_WIDTH and 
           right_paddle_pos[1] < ball_pos[1] < right_paddle_pos[1] + PADDLE_HEIGHT):
           ball_vel[0] = -ball_vel[0]
   ```

2. **Game Loop**:
   No game loop is provided to facilitate continuous gameplay. A structured main loop should be included that checks for events (like quitting the game), updates the game state, and draws the elements:

   ```python
   running = True
   while running:
       for event in pygame.event.get():
           if event.type == pygame.QUIT:
               running = False

       update_ball()
       
       # Handling paddle movement (basic example)
       keys = pygame.key.get_pressed()
       if keys[pygame.K_w] and left_paddle_pos[1] > 0:  # Move left paddle up
           left_paddle_pos[1] -= 5
       if keys[pygame.K_s] and left_paddle_pos[1] < HEIGHT - P