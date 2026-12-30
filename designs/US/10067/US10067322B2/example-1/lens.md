# Camera lens, 12 elements, 34.3 mm, f/1.4

- lens: US10067322B2/example-1
- source: US10067322B2
- example: Example 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.3
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, and optical apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 34.3 mm at
f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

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
| 10 | -1298.618 | 5.31 | air |  |
| 11 | 36.777 | 5.61 | 1.83481 / 42.7 | element 6 |
| 12 | 487.292 | 4.42 | air |  |
| 13 | 72.572 | 1.62 | 1.59522 / 67.7 | element 7 |
| 14 | 129.103 | 1.47 | 1.74 / 28.3 | element 8 |
| 15 | 27.831 | 8.44 | air |  |
| 16 | infinity | 7.59 | air | stop |
| 17 | -18.774 | 1.6 | 1.84666 / 23.8 | element 9 |
| 18 | 583.408 | 5.42 | 1.91082 / 35.3 | element 10 |
| 19 | -38.067 | 0.47 | air |  |
| 20 | 89.125 | 7.25 | 1.59522 / 67.7 | element 11 |
| 21 | -34.835 | 0.15 | air |  |
| 22 | -86.069 | 3.39 | 1.854 / 40.4 | element 12, asphere |
| 23 | -42.302 | 39.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.12577E-06 | -1.15654E-09 | -8.46367E-12 | 1.42353E-14 | -1.0663E-17 |
| 22 | 0 | -6.95173E-06 | -4.24366E-10 | -8.48206E-12 | 8.67675E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.3 | mm | 0.137 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.05 | mm | 0.156 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
