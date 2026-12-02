from functools import lru_cache


def partitions(total, upper):
    if total == 0:
        yield ()
        return
    for first in range(min(total, upper), 0, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


@lru_cache(maxsize=16384)
def transfers(parts):
    padded = parts + (0,)
    neighbors = set()
    for donor in range(len(parts)):
        for recipient in range(len(padded)):
            if recipient == donor:
                continue
            result = list(padded)
            result[donor] -= 1
            result[recipient] += 1
            target = tuple(sorted((part for part in result if part), reverse=True))
            if target != parts:
                neighbors.add(target)
    return frozenset(neighbors)


def dimension(vertex):
    def clique_size(candidates):
        best = 0
        while candidates and len(candidates) > best:
            chosen = min(candidates)
            candidates.remove(chosen)
            branch_size = 1 + clique_size(candidates.intersection(transfers(chosen)))
            best = max(best, branch_size)
        return best

    return clique_size(set(transfers(vertex)))


def main():
    vertices = edges = 0
    maxima = []
    for total in range(1, 21):
        dimensions = {vertex: dimension(vertex) for vertex in partitions(total, total)}
        expected = {size for size in range(1, total + 1)
                    if size * (size + 1) // 2 + 1 <= total} if total >= 2 else {0}
        if set(dimensions.values()) != expected:
            raise ValueError(('spectrum mismatch', total, set(dimensions.values()), expected))
        vertices += len(dimensions)
        jumps = []
        for vertex, local_dimension in dimensions.items():
            for neighbor in transfers(vertex):
                if neighbor not in dimensions or vertex not in transfers(neighbor):
                    raise ValueError(('asymmetric transfer', vertex, neighbor))
                if vertex < neighbor:
                    jump = abs(local_dimension - dimensions[neighbor])
                    if jump > 2:
                        raise ValueError(('jump greater than two', vertex, neighbor, jump))
                    jumps.append(jump)
        edges += len(jumps)
        maxima.append(max(jumps) if jumps else None)

    expected_maxima = [None, 0, 0] + [1] * 7 + [2, 1, 1] + [2] * 7
    if maxima != expected_maxima:
        raise ValueError(('maximum jump mismatch', maxima, expected_maxima))

    for parameter in range(4, 21):
        left = (parameter, parameter, parameter - 2, 1)
        right = (parameter, parameter, parameter - 1)
        if right not in transfers(left) or (dimension(left), dimension(right)) != (4, 2):
            raise ValueError(('sharp family mismatch', parameter))

    for padding in range(4, 13):
        left = (padding, 4, 4, 2, 1)
        right = (padding, 4, 4, 3)
        expected = (4, 2) if padding == 4 else (5, 3)
        if right not in transfers(left) or (dimension(left), dimension(right)) != expected:
            raise ValueError(('padded family mismatch', padding))

    print(f'n = 1..20: {vertices} vertices, {edges} edges; all absolute jumps <= 2.')
    print('Maximum jumps by n (none denotes an edgeless graph):')
    print(', '.join('none' if value is None else str(value) for value in maxima))
    print('k = 4..20: all displayed pairs are edges with endpoint dimensions (4, 2).')
    print('n = 1..20: the realized dimensions agree with the interval formula.')
    print('t = 4..12: all padded pairs are edges with endpoint dimensions (4, 2) for t = 4 and (5, 3) for t > 4.')


if __name__ == '__main__':
    main()
