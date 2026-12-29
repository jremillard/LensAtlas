# Zoom lens, 6 elements, 39.14 to 116.391 mm, f/4.63 to 10.81

- lens: US6236522B1/example-8
- source: US6236522B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 116.391
- f_number: 4.63 to 10.81
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 6
elements and 2 aspheric surfaces. The focal length is 39.14 to 116.391 mm at f/4.63 to 10.81. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 39.14 | 4.635 | not given | 2 | 3.629 | 15.875 | 8.71521 |
| 2 | 67.494 | 7.08 | not given | 5.22 | 7.154 | 7.413 | 31.16191 |
| 3 | 116.391 | 10.815 | not given | 10.031 | 9.533 | 2 | 69.138642 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.1609 | 1.8 | 1.78472 / 25.68 | element 1 |
| 2 | -1306.4491 | 0.15 | air |  |
| 3 | 22.3751 | 2.3 | 1.51823 / 58.9 | element 2 |
| 4 | 75.4689 | d4 | air |  |
| 5 | 24.3055 | 2.1 | 1.6727 / 32.1 | element 3 |
| 6 | 85.6262 | 0.9 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -17.3624 | 1.6 | 1.78472 / 25.68 | element 4 |
| 9 | -26.5734 | 3.7951 | air |  |
| 10 | 60.013 | 3.8 | 1.456 / 90.33 | element 5 |
| 11 | -17.9309 | d11 | air | asphere |
| 12 | -13.805 | 1.9 | 1.43875 / 94.99 | element 6, asphere |
| 13 | 59.7273 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.5467 | 7.4795E-05 | 2.8267E-07 | -1.3292E-09 | 2.033E-11 |
| 12 | -1.1771 | 2.3389E-05 | 1.1536E-07 | -1.0179E-09 | 1.0519E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.715 | mm | 0.0349 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 67.494 | mm | 0.27 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.161 | mm | 0.125 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 116.391 | mm | 0.466 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.142 | mm | 0.277 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
