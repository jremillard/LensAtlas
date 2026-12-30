# Zoom lens, 12 elements, 28.8 to 83 mm, f/3.5 to 5.4

- lens: US4240700A/example-6
- source: US4240700A
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 83
- f_number: 3.5 to 5.4
- half_field_deg: 38.1 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Wide angle zoom lens having a high
variation ratio". It has 12 elements with spherical surfaces only. The focal length is 28.8 to 83 mm
at f/3.5 to 5.4, with a half field of 38.1 to 14.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 38.1 | 0.98 | 32.08 | 1.09 | 41.856661 |
| 2 | not given | not given | not given | 9.37 | 23.69 | 8.22 | 41.868503 |
| 3 | 83 | 5.4 | 14.3 | 27.63 | 5.43 | 36.95 | 41.816233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.268 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 56.851 | 8.06 | 1.816 / 46.8 | element 2 |
| 3 | 7200 | d3 | air |  |
| 4 | 128.547 | 1.2 | 1.863 / 41.7 | element 3 |
| 5 | 18.176 | 8.89 | air |  |
| 6 | -75.123 | 1.4 | 1.618 / 63.4 | element 4 |
| 7 | 62.479 | 0.1 | air |  |
| 8 | 33 | 3.89 | 1.76182 / 26.6 | element 5 |
| 9 | 2639.805 | d9 | air |  |
| 10 | 38.025 | 1.8 | 1.816 / 46.8 | element 6 |
| 11 | 126.5 | 0.1 | air |  |
| 12 | 23.37 | 1.87 | 1.804 / 46.6 | element 7 |
| 13 | 40.949 | 3.54 | air |  |
| 14 | 27.773 | 1.78 | 1.64 / 60.2 | element 8 |
| 15 | 63.99 | 1.5 | air |  |
| 16 | -505.7 | 2.78 | 1.84666 / 23.9 | element 9 |
| 17 | 18.425 | 2.02 | air |  |
| 18 | 206.849 | 1.8 | 1.55361 / 51.2 | element 10 |
| 19 | -55.409 | 0.5 | air |  |
| 20 | 755.31 | 1.8 | 1.5927 / 35.3 | element 11 |
| 21 | -60.691 | d21 | air |  |
| 22 | 52.2 | 2.5 | 1.58144 / 40.7 | element 12 |
| 23 | 102 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 50.00 mm and F/4.4 for position 2, but its spaces give 38.2 mm, with the image
  in the right place. So they belong to another position, or two of them are misprinted. The spaces
  are kept.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
