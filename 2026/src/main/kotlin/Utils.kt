import kotlin.io.path.Path
import kotlin.io.path.readText

fun getInput(name: String): String =
    Path("src/main/resources/$name.txt").readText().trimEnd()
