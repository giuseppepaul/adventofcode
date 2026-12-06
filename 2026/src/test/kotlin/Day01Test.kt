import org.junit.jupiter.api.Test
import kotlin.test.assertEquals

class Day01Test {
    val sampleInput = getInput("Day01Sample").lines()

    @Test
    fun `part 1`() {
        assertEquals(186276, Day01.part1(sampleInput))
    }

    @Test
    fun `part 2`() {
        assertEquals(193050, Day01.part2(sampleInput))
    }
}