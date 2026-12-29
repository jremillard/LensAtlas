# Zoom lens, 9 elements, 5.4 to 16 mm, f/2.5 to 4.2

- lens: US6522476B2/embodiment-2
- source: US6522476B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 16
- f_number: 2.5 to 4.2
- half_field_deg: 32.6 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Three-group zoom lens". It has 9 elements and 2
aspheric surfaces. The focal length is 5.4 to 16 mm at f/2.5 to 4.2, with a half field of 32.6 to
11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.5 | 32.6 | 20.857 | 2.505 | 0.001248 |
| 2 | 10.8 | 3.3 | 17.1 | 6.792 | 7.205 | 0.004646 |
| 3 | 16 | 4.2 | 11.7 | 2.222 | 11.731 | 0.008702 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.142 | 2.54 | 1.58913 / 61.2 | element 1 |
| 2 | -133.765 | 0.2 | air |  |
| 3 | 34.341 | 1.13 | 1.83481 / 42.7 | element 2 |
| 4 | 10.711 | 2.13 | air |  |
| 5 | 161.643 | 1 | 1.804 / 46.6 | element 3 |
| 6 | 8.99 | 1.92 | air |  |
| 7 | 11.654 | 2.08 | 1.80518 / 25.4 | element 4 |
| 8 | 39.607 | d8 | air |  |
| 9 | infinity | 0.7 | air | stop in the patent, stop |
| 10 | 13.234 | 1.36 | 1.6968 / 55.5 | 9 in the patent, element 5 |
| 11 | -212.728 | 0.2 | air | 10 in the patent |
| 12 | 6.231 | 1.96 | 1.58913 / 61.2 | 11 in the patent, element 6 |
| 13 | 41.951 | 3.03 | 1.80518 / 25.4 | 12 in the patent, element 7 |
| 14 | 4.989 | 0.49 | air | 13 in the patent |
| 15 | 14.131 | 1.55 | 1.58913 / 61.2 | 14 in the patent, element 8, asphere |
| 16 | -250.752 | d16 | air | 15 in the patent |
| 17 | 29.549 | 1.73 | 1.6935 / 53.2 | 16 in the patent, element 9, asphere |
| 18 | -71.959 | 3.442 | air | 17 in the patent |
| 19 | infinity | 1.8 | 1.51633 / 64.1 | 18 in the patent |
| 20 | infinity | d20 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | 0 | -8.17E-04 | -6.24E-05 |
| 17 | 0 | 4.46E-05 | 1.99E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
