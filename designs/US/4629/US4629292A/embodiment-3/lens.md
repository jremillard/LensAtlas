# Zoom lens, 12 elements, 72 to 205 mm, f/4

- lens: US4629292A/embodiment-3
- source: US4629292A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 205
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small telephoto zoom lens". It has 12 elements
with spherical surfaces only. The focal length is 72 to 205 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 72 | 4 | not given | 2.125 | 30.606 | 16.374 | 58.514817 |
| 2 | 121.491 | 4 | not given | 27.179 | 19.727 | 2.2 | 58.513685 |
| 3 | 205 | 4 | not given | 42.027 | 1.369 | 5.71 | 58.513083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.497 | 2.5 | 1.76182 / 26.6 | element 1 |
| 2 | 72.645 | 6.45 | 1.58913 / 61.3 | element 2 |
| 3 | -702.67 | 0.2 | air |  |
| 4 | 82.059 | 5.2 | 1.58913 / 61.3 | element 3 |
| 5 | 3277.44 | d5 | air |  |
| 6 | -343.864 | 3.58 | 1.84666 / 23.8 | element 4 |
| 7 | -39.041 | 1.5 | 1.713 / 53.9 | element 5 |
| 8 | 51.689 | 3.78 | air |  |
| 9 | -44.877 | 1.5 | 1.6968 / 55.5 | element 6 |
| 10 | 264.786 | d10 | air |  |
| 11 | 112.32 | 5.8 | 1.56883 / 56 | element 7 |
| 12 | -29.355 | 1.45 | 1.7552 / 27.5 | element 8 |
| 13 | -56.261 | d13 | air |  |
| 14 | 36.247 | 6 | 1.56883 / 56 | element 9 |
| 15 | 675.795 | 7.18 | air |  |
| 16 | -138.188 | 2 | 1.80518 / 25.2 | element 10 |
| 17 | 172.386 | 20.4 | air |  |
| 18 | 171.169 | 5 | 1.58144 / 40.9 | element 11 |
| 19 | -54.411 | 9.48 | air |  |
| 20 | -25.62 | 1.8 | 1.713 / 53.9 | element 12 |
| 21 | -48.663 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58.513 | mm | 0.234 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 121.491 | mm | 0.486 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.513 | mm | 0.234 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 205 | mm | 0.82 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.513 | mm | 0.234 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the Abbe number of surface 2 as "613." and that of surface 9 as -55.5, misprints
  for 61.3 and 55.5.
