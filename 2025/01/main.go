package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

func main() {
	file, err := os.Open("./input.txt")

	if err != nil {
		panic(err)
	}
	defer file.Close()

	var lines []string
	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		line := scanner.Text()
		if line != "" {
			lines = append(lines, line)
		}
	}
	if err := scanner.Err(); err != nil {
		panic(err)
	}

	fmt.Printf("Part A %d\n", solveA(lines))
	fmt.Printf("Part B %d\n", solveB(lines))
}

func solveA(lines []string) int {
	count := 0
	current := 50

	for _, line := range lines {
		dir := line[0]
		ticks, _ := strconv.Atoi(line[1:])

		if dir == 'R' {
			current = current + ticks
		} else {
			current = current - ticks
		}

		if current%100 == 0 {
			count++
		}
	}

	return count
}

func solveB(lines []string) int {
	count := 0
	current := 50

	for _, line := range lines {
		dir := line[0]
		ticks, _ := strconv.Atoi(line[1:])

		if dir == 'R' {
			for i := 0; i < ticks; i++ {
				current++
				if current%100 == 0 {
					count++
				}
			}
		} else {
			for i := 0; i < ticks; i++ {
				current--
				if current%100 == 0 {
					count++
				}
			}
		}
	}

	return count
}
