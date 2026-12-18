"""Capstone solutions

Your solutions for the capstone. This is the only file you edit and submit.

- Write your code inside the functions below. Do not rename them.
- You may add your own helper functions.
- Keep any testing code under  if __name__ == "__main__":  at the bottom.
  Code outside functions runs whenever the file is loaded, and can break the
  board and the grading.
- To see your code on the board, run:  python students_run_test.py
"""

# Fill in your details. These are used to identify your submission.
Full_Name = "RITIKA SHARMA"
Enrolment_no= "26080126"


# ---------------------------------------------------------------------------
# Rules for every level
#
# - Each move is one square: 'R' right (x + 1), 'L' left (x - 1),
#   'U' up (y + 1), 'D' down (y - 1).
# - Points are (x, y) tuples of whole numbers. They can be negative.
# - Return a list of moves, for example ['R', 'R', 'U'].
# - Use the fewest moves you can.
# - The ball must stay on the grid: the rectangle around every point in the
#   question. The ring of cells around it is a no-entry zone.
# - Your code is also graded on cases you cannot see. Each level says what is
#   always true for its cases. Your code must work for any case like that.
# ---------------------------------------------------------------------------


def level_1(start, end):
    """Level 1: Reach the end.

    Move the ball from start to end.

    Example: from (0, 0) to (2, 1), return ['R', 'R', 'U'].

    Always true: start and end are never the same point.
    """

    moves = []

    x1, y1 = start
    x2, y2 = end

    # Move horizontally
    if x2 > x1:
        moves += ['R'] * (x2 - x1)
    else:
        moves += ['L'] * (x1 - x2)

    # Move vertically
    if y2 > y1:
        moves += ['U'] * (y2 - y1)
    else:
        moves += ['D'] * (y1 - y2)

    return moves


def level_2(start, passenger, end):
    """Level 2: Pick up a passenger.

    Drive from start to the passenger, then on to the end.

    Always true: there are no obstacles.
    """

    moves = []

    # Starting coordinates
    x1, y1 = start

    # Passenger coordinates
    x2, y2 = passenger

    # Destination coordinates
    x3, y3 = end

    # First journey: Start to Passenger

    if x2 > x1:
        moves += ['R'] * (x2 - x1)
    else:
        moves += ['L'] * (x1 - x2)

    if y2 > y1:
        moves += ['U'] * (y2 - y1)
    else:
        moves += ['D'] * (y1 - y2)

    # Second journey: Passenger to End

    if x3 > x2:
        moves += ['R'] * (x3 - x2)
    else:
        moves += ['L'] * (x2 - x3)

    if y3 > y2:
        moves += ['U'] * (y3 - y2)
    else:
        moves += ['D'] * (y2 - y3)

    return moves


def level_3(start, end, rock):
    """Level 3: Rock in the field.

    A rock sits at the point `rock`. Reach the end without hitting it.

    Always true:
    - The rock is on the path that moves sideways first, then up or down.
    - Start and end are never in a straight line.
    - The rock is never on the start or the end.
    """
    moves = []

    x1, y1 = start
    x2, y2 = end

    # First move vertically
    if y2 > y1:
        moves += ['U'] * (y2 - y1)
    else:
        moves += ['D'] * (y1 - y2)

    # Then move horizontally
    if x2 > x1:
        moves += ['R'] * (x2 - x1)
    else:
        moves += ['L'] * (x1 - x2)

    return moves


from collections import deque


def level_4(start, end, wall, gap):
    """Level 4: Wall near the start.

    `wall` is 'row' or 'column'. The wall fills that whole row (or column) of
    the grid, except for one gap at the point `gap`.

    Always true:
    - Start and end are at opposite corners of the grid.
    - The wall is in the row (or column) right next to the start.
    - The gap is at one end of the wall, in line with the start or the end.
    - For a row wall, start and end are at least two rows apart. For a column
      wall, they are at least two columns apart.
    """

    # Determine the playable grid boundaries
    x_min = min(start[0], end[0], gap[0])
    x_max = max(start[0], end[0], gap[0])

    y_min = min(start[1], end[1], gap[1])
    y_max = max(start[1], end[1], gap[1])

    # Build the wall
    blocked = set()

    if wall == 'row':
        blocked = {
            (x, gap[1])
            for x in range(x_min, x_max + 1)
        }
    else:
        blocked = {
            (gap[0], y)
            for y in range(y_min, y_max + 1)
        }

    # The gap is the only open cell in the wall
    blocked.discard(gap)

    # BFS initialization
    queue = deque([start])

    visited = {start: None}
    previous_move = {}

    directions = [
        ('R', (1, 0)),
        ('L', (-1, 0)),
        ('U', (0, 1)),
        ('D', (0, -1))
    ]

    # Breadth-First Search
    while queue:

        current = queue.popleft()

        if current == end:
            break

        for move, (dx, dy) in directions:

            nxt = (current[0] + dx, current[1] + dy)

            if not (
                x_min <= nxt[0] <= x_max
                and y_min <= nxt[1] <= y_max
            ):
                continue

            if nxt in blocked or nxt in visited:
                continue

            visited[nxt] = current
            previous_move[nxt] = move

            queue.append(nxt)

    # Reconstruct the shortest path
    moves = []
    current = end

    while current != start:

        moves.append(previous_move[current])
        current = visited[current]

    moves.reverse()

    return moves


def level_5(start, stops, end):
    """Level 5: Delivery round.

    `stops` is a list of points, in no particular order. Visit every stop,
    then reach the end, in the fewest moves.

    Always true:
    - All the stops lie along one route from start to end, so you never need
      to step backwards.
    - There are no obstacles.
    """

    x1, y1 = start
    x2, y2 = end

    # Determine the direction of travel
    dx = 1 if x2 >= x1 else -1
    dy = 1 if y2 >= y1 else -1

    # Sort delivery stops in the order encountered
    stops = sorted(
        stops,
        key=lambda p: (
            (p[0] - x1) * dx + (p[1] - y1) * dy
        )
    )

    moves = []
    current = start

    # Visit every delivery stop
    for stop in stops:

        x, y = current
        sx, sy = stop

        if sx > x:
            moves += ['R'] * (sx - x)
        elif sx < x:
            moves += ['L'] * (x - sx)

        if sy > y:
            moves += ['U'] * (sy - y)
        elif sy < y:
            moves += ['D'] * (y - sy)

        current = stop

    # Finally reach the destination
    x, y = current
    ex, ey = end

    if ex > x:
        moves += ['R'] * (ex - x)
    elif ex < x:
        moves += ['L'] * (x - ex)

    if ey > y:
        moves += ['U'] * (ey - y)
    elif ey < y:
        moves += ['D'] * (y - ey)

    return moves


def level_6(start, passengers, end):
    """Level 6: Choose the best passenger.

    `passengers` is a list of points. Pick up just one of them, then reach the
    end. Choose the passenger that makes the whole trip shortest.

    Always true: there are no obstacles.
    """

    # Calculate Manhattan distance
    def distance(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    # Find the passenger with the shortest complete journey
    best_passenger = min(
        passengers,
        key=lambda p: distance(start, p) + distance(p, end)
    )

    moves = []

    # Helper function to move between two coordinates
    def move_to(current, target):

        x, y = current
        tx, ty = target

        if tx > x:
            moves.extend(['R'] * (tx - x))
        elif tx < x:
            moves.extend(['L'] * (x - tx))

        if ty > y:
            moves.extend(['U'] * (ty - y))
        elif ty < y:
            moves.extend(['D'] * (y - ty))

    # Start -> Passenger
    move_to(start, best_passenger)

    # Passenger -> End
    move_to(best_passenger, end)

    return moves


def level_7(start, end, river_y, bridge_x):
    """Level 7: River with a bridge.

    A river fills the whole row y = river_y, across the full width of the
    grid. The only dry cell in that row is the bridge at (bridge_x, river_y).

    Always true:
    - The river's row is between the start's row and the end's row, and is
      never the start's or the end's row.
    - The bridge can be anywhere along the river, even off to the side of
      both start and end.
    """

    moves = []

    bridge = (bridge_x, river_y)

    def move_to(current, target):

        x, y = current
        tx, ty = target

        if tx > x:
            moves.extend(['R'] * (tx - x))
        elif tx < x:
            moves.extend(['L'] * (x - tx))

        if ty > y:
            moves.extend(['U'] * (ty - y))
        elif ty < y:
            moves.extend(['D'] * (y - ty))

    # Start -> Bridge
    move_to(start, bridge)

    # Bridge -> End
    # Move vertically FIRST to avoid travelling along the river
    x, y = bridge
    ex, ey = end

    if ey > y:
        moves.extend(['U'] * (ey - y))
    elif ey < y:
        moves.extend(['D'] * (y - ey))

    # Now move horizontally
    if ex > x:
        moves.extend(['R'] * (ex - x))
    elif ex < x:
        moves.extend(['L'] * (x - ex))

    return moves


def level_8(start, end, river_y, bridges):
    """Level 8: Choose the better bridge.

    Like Level 7, but `bridges` is a list of the bridges' x values. Use the
    bridge that gives the shorter trip.

    Always true: the same as Level 7, for every bridge.
    """

    moves = []

    # Select the bridge with minimum total distance
    best_bridge = min(
        bridges,
        key=lambda bx: (
            abs(bx - start[0])
            + abs(river_y - start[1])
            + abs(end[0] - bx)
            + abs(end[1] - river_y)
        )
    )

    bridge = (best_bridge, river_y)

    def move_to(current, target):

        x, y = current
        tx, ty = target

        if tx > x:
            moves.extend(['R'] * (tx - x))
        elif tx < x:
            moves.extend(['L'] * (x - tx))

        if ty > y:
            moves.extend(['U'] * (ty - y))
        elif ty < y:
            moves.extend(['D'] * (y - ty))

    # Start -> Selected bridge
    move_to(start, bridge)

    # Bridge -> End
    x, y = bridge
    ex, ey = end

    # Move vertically first
    if ey > y:
        moves.extend(['U'] * (ey - y))
    elif ey < y:
        moves.extend(['D'] * (y - ey))

    # Then move horizontally
    if ex > x:
        moves.extend(['R'] * (ex - x))
    elif ex < x:
        moves.extend(['L'] * (x - ex))

    return moves



def level_9(start, end, rivers):
    """Level 9: Several rivers.

    `rivers` is a list of (river_y, bridge_x) pairs. Each river fills its whole
    row except for its bridge. Cross them all and reach the end.

    Always true:
    - The rivers are listed in the order you meet them, going from start to end.
    - There is at least one dry row between any two rivers.
    - No river is on the start's row or the end's row.
    """

    # Find the grid boundaries
    points = [start, end]

    for river_y, bridge_x in rivers:
        points.append((bridge_x, river_y))

    x_min = min(p[0] for p in points)
    x_max = max(p[0] for p in points)

    y_min = min(p[1] for p in points)
    y_max = max(p[1] for p in points)

    # Create water obstacles
    blocked = set()

    for river_y, bridge_x in rivers:

        for x in range(x_min, x_max + 1):

            if x != bridge_x:
                blocked.add((x, river_y))

    # BFS initialization
    queue = deque([start])

    visited = {start: None}
    previous_move = {}

    directions = [
        ('R', (1, 0)),
        ('L', (-1, 0)),
        ('U', (0, 1)),
        ('D', (0, -1))
    ]

    # Breadth-First Search
    while queue:

        current = queue.popleft()

        if current == end:
            break

        for move, (dx, dy) in directions:

            nxt = (
                current[0] + dx,
                current[1] + dy
            )

            # Stay inside the grid
            if not (
                x_min <= nxt[0] <= x_max
                and y_min <= nxt[1] <= y_max
            ):
                continue

            # Avoid water and visited positions
            if nxt in blocked or nxt in visited:
                continue

            visited[nxt] = current
            previous_move[nxt] = move

            queue.append(nxt)

    # Reconstruct the shortest path
    moves = []
    current = end

    while current != start:

        moves.append(previous_move[current])
        current = visited[current]

    moves.reverse()

    return moves




def level_10(start, passenger, end, rocks):
    """Level 10: Passenger past the rocks.

    Pick up the passenger, then reach the end. `rocks` is a list of points.

    Always true:
    - One rock blocks the corner route to the passenger that goes sideways
      first, and another blocks the one that goes up or down first.
    - No rock is right next to the start or the passenger.
    - A route with the fewest moves exists for both parts of the trip.
    """

    # Convert rocks into a set for faster checking
    blocked = set(rocks)

    # Determine the playable grid boundaries
    points = [start, passenger, end] + list(rocks)

    x_min = min(p[0] for p in points)
    x_max = max(p[0] for p in points)

    y_min = min(p[1] for p in points)
    y_max = max(p[1] for p in points)

    # BFS helper function
    def shortest_path(source, target):

        queue = deque([source])

        visited = {source: None}
        previous_move = {}

        directions = [
            ('R', (1, 0)),
            ('L', (-1, 0)),
            ('U', (0, 1)),
            ('D', (0, -1))
        ]

        while queue:

            current = queue.popleft()

            if current == target:
                break

            for move, (dx, dy) in directions:

                nxt = (
                    current[0] + dx,
                    current[1] + dy
                )

                # Check grid boundaries
                if not (
                    x_min <= nxt[0] <= x_max
                    and y_min <= nxt[1] <= y_max
                ):
                    continue

                # Avoid rocks
                if nxt in blocked:
                    continue

                # Avoid revisiting positions
                if nxt in visited:
                    continue

                visited[nxt] = current
                previous_move[nxt] = move

                queue.append(nxt)

        # Reconstruct shortest path
        moves = []
        current = target

        while current != source:

            moves.append(previous_move[current])
            current = visited[current]

        moves.reverse()

        return moves

    # Journey 1: Start -> Passenger
    first_part = shortest_path(start, passenger)

    # Journey 2: Passenger -> End
    second_part = shortest_path(passenger, end)

    return first_part + second_part


if __name__ == "__main__":
    # You can test your functions here. This part does not affect grading.
    print(level_1((0, 0), (3, 3)))
