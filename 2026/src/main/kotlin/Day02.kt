const val waypoints = "roygbv"

fun main() {
    val input = getInput("Day02")
    println("Part 1: " + accDist(input))
    println("Part 2: " + part2(input))
}

fun accDist(input: String): Int {
    var prevIndex = 0
    return input.fold(0, { acc, char ->
            val nextIndex = waypoints.indexOf(char)
            val dist = if (prevIndex < nextIndex) acc + (nextIndex - prevIndex) else acc + (waypoints.length - prevIndex) + nextIndex
            prevIndex = nextIndex
            dist
        })
}

fun part2(input: String): Int {
    val stuff = (waypoints.drop(1) + waypoints.first()).reversed()
    return accDist(input.toList().sortedBy{ stuff.indexOf(it)}.joinToString(""))
}