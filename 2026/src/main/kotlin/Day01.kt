object Day01 {
    fun part1(input: List<String>): Int =
        multiplyCount(groupAndCount(input).entries.sortedByDescending { it.value })

    fun part2(input: List<String>): Int =
        multiplyCount(groupAndCount(input).entries.sortedBy { it.value })
}

fun groupAndCount(input: List<String>): Map<String, Int> = input.groupingBy { it }.eachCount()

fun multiplyCount(items: List<Map.Entry<String, Int>>, count: Int = 3): Int =
    items.take(count)
        .map{ it.key.toInt() }
        .reduce{ acc, curr -> acc * curr }

fun main() {
    val input = getInput("Day01").lines()
    println("Part 1: " + Day01.part1(input))
    println("Part 2: " + Day01.part2(input))
}