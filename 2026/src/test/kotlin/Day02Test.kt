import org.junit.jupiter.api.Test
import kotlin.test.assertEquals

class Day02Test {
    @Test
    fun `Part 1`() {
        assertEquals(
            16, accDist(
                "obbvb"
            )
        )
        assertEquals(
            11, accDist(
                "roygbv"
            )
        )
        assertEquals(
            30, accDist(
                "vbgyor"
            )
        )
        assertEquals(
            35, accDist(
                "vvvvvv"
            )
        )
    }

    @Test
    fun `Part 2`() {
        assertEquals(
            32, part2(
                "rybryb"
            )
        )
        assertEquals(
            33, part2(
                "vrvbvg"
            )
        )
        assertEquals(
            55, part2(
                "groovyyoyo"
            )
        )
        assertEquals(
            103, part2(
                "roygbvroygbvroygbv"
            )
        )
    }

}