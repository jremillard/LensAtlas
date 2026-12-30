# Zoom lens, 8 elements, 36 to 68.19 mm, f/4 to 4.5

- lens: US4726666A/embodiment-3
- source: US4726666A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.19
- f_number: 4 to 4.5
- half_field_deg: 31.5 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Two-group zoom lens". It has 8
elements and 2 aspheric surfaces. The focal length is 36 to 68.19 mm at f/4 to 4.5, with a half
field of 31.5 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 4 | 31.5 | 26.32 | 36.068592 |
| 2 | 49.86 | not given | not given | 11 | 44.377812 |
| 3 | 68.19 | 4.5 | 17.5 | 0.3 | 55.372764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.928 | 1.58 | 1.72342 / 38 | element 1 |
| 2 | 21.673 | 4.2 | air |  |
| 3 | 77.769 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 41.343 | 2.46 | air |  |
| 5 | 28.543 | 3 | 1.80518 / 25.4 | element 3 |
| 6 | 63.422 | d6 | air |  |
| 7 | 18.847 | 3.4 | 1.58913 / 61 | element 4 |
| 8 | 289.176 | 2 | air |  |
| 9 | 15.849 | 3.1 | 1.58913 / 61 | element 5 |
| 10 | 30.532 | 1 | air |  |
| 11 | 119.937 | 2.77 | 1.80518 / 25.4 | element 6 |
| 12 | 13.12 | 2 | air |  |
| 13 | 19.607 | 2.66 | 1.6727 / 32.1 | element 7 |
| 14 | 127.394 | 3.13 | air |  |
| 15 | -48.128 | 1.5 | 1.492 / 55 | element 8, asphere |
| 16 | -90.852 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 36.6089 | -6.92527E-06 | 4.9E-12 | 1.00873E-10 | -8.08702E-13 | 1.78098E-12 |
| 16 | -23.0781 | 4.36914E-06 | -7.3E-12 | -5.53275E-09 | 0 | 5.45593E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 49.86 | mm | 0.199 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 68.19 | mm | 0.273 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.07 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.37 | mm | 0.177 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.36 | mm | 0.221 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
