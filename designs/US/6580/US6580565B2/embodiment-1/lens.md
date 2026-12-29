# Zoom lens, 10 elements, 8.1 to 28.75 mm, f/2.5 to 4.5

- lens: US6580565B2/embodiment-1
- source: US6580565B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 28.75
- f_number: 2.5 to 4.5
- half_field_deg: 31.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 8.1 to 28.75 mm at f/2.5 to 4.5, with a half field of 31.9 to
9.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 2.5 | 31.9 | 2 | 20.57 | 2.83 | 1.987986 |
| 2 | 18.4 | 3.3 | 14.2 | 8.49 | 7.4 | 10.23 | 1.976468 |
| 3 | 28.75 | 4.5 | 9.4 | 9.92 | 2.48 | 18.02 | 1.951627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.606 | 3.49 | 1.48749 / 70.2 | element 1 |
| 2 | -60.411 | d2 | air |  |
| 3 | -52.275 | 1 | 1.83481 / 42.7 | element 2 |
| 4 | 11.056 | 2.23 | air |  |
| 5 | -25.361 | 1 | 1.83481 / 42.7 | element 3 |
| 6 | 72.689 | 2.78 | air |  |
| 7 | 34.413 | 2.04 | 1.80518 / 25.4 | element 4 |
| 8 | -44.443 | d8 | air |  |
| 9 | 14.353 | 2.05 | 1.6968 / 55.5 | element 5 |
| 10 | -122.498 | 0.1 | air |  |
| 11 | 10.626 | 2.7 | 1.60311 / 60.7 | element 6 |
| 12 | -43.93 | 3.55 | 1.80518 / 25.4 | element 7 |
| 13 | 11.568 | 2.97 | air |  |
| 14 | 13.464 | 2.05 | 1.58913 / 61.2 | element 8, asphere |
| 15 | -414 | 1 | 1.61772 / 49.8 | element 9 |
| 16 | 8.834 | d16 | air |  |
| 17 | 20.393 | 2.4 | 1.58913 / 61.2 | element 10, asphere |
| 18 | -36.803 | 1.81 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -5.2491E-04 | -8.7439E-06 | -4.0277E-08 |
| 17 | 0 | 5.9492E-05 | -2.9752E-07 | 7.1328E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 18.4 | mm | 0.0736 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 28.75 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
