# Camera lens, 12 elements, 34.3 mm, f/1.4

- lens: US10067322B2/example-1
- source: US10067322B2
- example: Example 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 34.3
- f_number: 1.4
- half_field_deg: 32.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, and optical apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 34.3 mm at
f/1.4, with a half field of 32.24 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d10 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 34.3 | 1.4 | 32.24 | infinity | 5.31 | 8.44 | 39.05 |
| 2 | not given | not given | not given | 1623.94 | 4.83 | 8.19 | 39.78 |
| 3 | not given | not given | not given | 873.94 | 4.42 | 7.97 | 40.41 |
| 4 | not given | not given | not given | 373.94 | 3.33 | 7.34 | 42.13 |
| 5 | not given | not given | not given | 173.94 | 1.4 | 6.08 | 45.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.363 | 2.87 | 1.6727 / 32.1 | element 1 |
| 2 | 33.914 | 7.8 | air |  |
| 3 | 130.344 | 2.45 | 1.58144 / 40.8 | element 2 |
| 4 | 47.887 | 4.4 | air |  |
| 5 | 94.747 | 3.26 | 2.001 / 29.1 | element 3 |
| 6 | 411.908 | 0.28 | air |  |
| 7 | 68.084 | 3.45 | 1.58313 / 59.4 | element 4 |
| 8 | 36.999 | 4.44 | air | asphere |
| 9 | 62.119 | 5.32 | 1.91082 / 35.3 | element 5 |
| 10 | -1298.618 | d10 | air |  |
| 11 | 36.777 | 5.61 | 1.83481 / 42.7 | element 6 |
| 12 | 487.292 | 4.42 | air |  |
| 13 | 72.572 | 1.62 | 1.59522 / 67.7 | element 7 |
| 14 | 129.103 | 1.47 | 1.74 / 28.3 | element 8 |
| 15 | 27.831 | d15 | air |  |
| 16 | infinity | 7.59 | air | stop |
| 17 | -18.774 | 1.6 | 1.84666 / 23.8 | element 9 |
| 18 | 583.408 | 5.42 | 1.91082 / 35.3 | element 10 |
| 19 | -38.067 | 0.47 | air |  |
| 20 | 89.125 | 7.25 | 1.59522 / 67.7 | element 11 |
| 21 | -34.835 | 0.15 | air |  |
| 22 | -86.069 | 3.39 | 1.854 / 40.4 | element 12, asphere |
| 23 | -42.302 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.12577E-06 | -1.15654E-09 | -8.46367E-12 | 1.42353E-14 | -1.0663E-17 |
| 22 | 0 | -6.95173E-06 | -4.24366E-10 | -8.48206E-12 | 8.67675E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.3 | mm | 0.137 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances are the printed ones, which count from the image plane, minus the length of
  the lens. With them the image stays in its plane.
- For near objects the patent prints the first two spaces only. The first lens group stands still,
  so the last space grows by what the other two lose. The printed object distances confirm it.
