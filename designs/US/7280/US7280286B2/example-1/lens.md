# Zoom lens, 16 elements, 16.5 to 131 mm, f/3.6 to 5.9

- lens: US7280286B2/example-1
- source: US7280286B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 131
- f_number: 3.6 to 5.9
- half_field_deg: 43.6 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 16.5 to 131 mm at f/3.6 to 5.9, with a half field of 43.6 to
6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | s14 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.6 | 43.6 | 1.91 | 21.5 | 21 | 1.1 | 20.67 | 37.993181 |
| 2 | 50 | 5.1 | 16.1 | 23.15 | 7.15 | 6.65 | 14.83 | 6.94 | 52.827253 |
| 3 | 131 | 5.9 | 6.3 | 49.57 | 1.5 | 1 | 20.21 | 1.57 | 60.308454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.5546 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 66.7784 | 7 | 1.64 / 60.1 | element 2 |
| 3 | 1067.8052 | 0.1 | air |  |
| 4 | 60.0769 | 5 | 1.62041 / 60.3 | element 3 |
| 5 | 207.1273 | d5 | air |  |
| 6 | -4378.6441 | 0.05 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 166.176 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 13.5653 | 5.4 | air |  |
| 9 | -33.1216 | 0.9 | 1.804 / 46.6 | element 6 |
| 10 | 45.4545 | 0.1 | air |  |
| 11 | 30.7925 | 4.5 | 1.80518 / 25.4 | element 7 |
| 12 | -26.3806 | 0.36 | air |  |
| 13 | -21.6727 | 0.8 | 1.804 / 46.6 | element 8 |
| 14 | -75.617 | d14 | air |  |
| 15 | 71.3254 | 2.8 | 1.5168 / 64.1 | element 9 |
| 16 | -42.6068 | 0.1 | air |  |
| 17 | 31.1567 | 3.2 | 1.5168 / 64.1 | element 10 |
| 18 | -16.7666 | 0.8 | 1.80518 / 25.4 | element 11 |
| 19 | -36.0879 | d19 | air |  |
| 20 | -58.5031 | 2.6 | 1.84666 / 23.8 | element 12 |
| 21 | -23.4581 | 0.8 | 1.804 / 46.6 | element 13 |
| 22 | 60.6686 | d22 | air |  |
| 23 | 297.9151 | 4.3 | 1.58913 / 61.2 | element 14 |
| 24 | -24.0171 | 0.1 | air |  |
| 25 | 61.494 | 3.8 | 1.5168 / 64.1 | element 15 |
| 26 | -44.8361 | 1.32 | air |  |
| 27 | -25.4443 | 1.1 | 1.80518 / 25.4 | element 16 |
| 28 | -77.7656 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.0584E-05 | -5.7658E-08 | -1.8724E-10 | 1.1512E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop 0.5 mm in front of the first surface of the third lens group, surface 15,
  and it moves with that group.
