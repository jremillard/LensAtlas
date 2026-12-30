# Zoom lens, 13 elements, 80 to 200 mm, f/4.5

- lens: US4223981A/embodiment-6
- source: US4223981A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 200
- f_number: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Telephoto zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 80 to 200 mm at f/4.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 4.5 | not given | 1.367 | 27.304 | 20.568 | 54.155794 |
| 2 | 126.5 | 4.5 | not given | 28.089 | 17.304 | 3.846 | 54.116753 |
| 3 | 200 | 4.5 | not given | 44.989 | 1.492 | 2.758 | 54.022367 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.587 | 1.8 | 1.80518 / 25.5 | element 1 |
| 2 | 78.777 | 5 | 1.52 / 70.1 | element 2 |
| 3 | -495.132 | 0.1 | air |  |
| 4 | 80.5 | 4.5 | 1.51118 / 50.9 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -3000 | 1.3 | 1.713 / 53.9 | element 4 |
| 7 | 39.377 | 5.7 | air |  |
| 8 | -46.793 | 1.1 | 1.58913 / 61.2 | element 5 |
| 9 | 47.803 | 3.7 | 1.80518 / 25.5 | element 6 |
| 10 | 858.884 | d10 | air |  |
| 11 | -137.843 | 3 | 1.50137 / 56.5 | element 7 |
| 12 | -78.921 | 0.1 | air |  |
| 13 | 103.905 | 6.6 | 1.52 / 70.1 | element 8 |
| 14 | -51.174 | 1.3 | 1.75692 / 31.7 | element 9 |
| 15 | -95.355 | d15 | air |  |
| 16 | 32.05 | 7.73 | 1.6583 / 57.3 | element 10 |
| 17 | -6557.936 | 5.15 | air |  |
| 18 | -151.186 | 2.9 | 1.74077 / 27.7 | element 11 |
| 19 | 77.279 | 37.35 | air |  |
| 20 | -17.62 | 1.45 | 1.76684 / 46.6 | element 12 |
| 21 | -32 | 0.8 | air |  |
| 22 | 500 | 6.28 | 1.54072 / 47.2 | element 13 |
| 23 | -37.738 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 126.5 | mm | 0.506 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 1 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54.181 | mm | 0.217 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.181 | mm | 0.217 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
