# Zoom lens of a digital camera, 11 elements, 5.899 to 23.611 mm, f/3.04 to 3.72

- lens: US6924938B2/example-1-4-table-13
- source: US6924938B2
- example: Example 1-4, table 13
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.899 to 23.611
- f_number: 3.04 to 3.72
- half_field_deg: 38.2 to 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a digital camera, by Ricoh, with 3 groups and 3 aspheric surfaces. Three lenses
cemented together in the group behind the stop correct the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 5.899 | 3.04 | 38.2 | 1 | 14.87 | 4.812 | 0.998771 |
| 2 | 11.108 | not given | not given | 5.956 | 6.058 | 7.771 | 0.998712 |
| 3 | 23.611 | 3.72 | 11.1 | 14.67 | 0.882 | 9.585 | 0.999901 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.733 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 23.249 | 2.992 | 1.497 / 81.6 | element 2 |
| 3 | 50.425 | 0.1 | air |  |
| 4 | 19.468 | 3.048 | 1.72916 / 54.7 | element 3, asphere |
| 5 | 67.451 | d5 | air |  |
| 6 | 86.341 | 0.8 | 1.80518 / 25.5 | element 4, asphere |
| 7 | 5.603 | 4.512 | air |  |
| 8 | -9.394 | 0.8 | 1.497 / 81.6 | element 5 |
| 9 | 13.186 | 2.087 | 1.84666 / 23.8 | element 6 |
| 10 | -33.54 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 9.855 | 1.418 | 1.74077 / 27.8 | element 7 |
| 13 | 615.63 | 1.279 | air |  |
| 14 | 8.944 | 1.382 | 1.84666 / 23.8 | element 8 |
| 15 | 4.082 | 2.977 | 1.64 / 60.2 | element 9 |
| 16 | -6.047 | 2.648 | 1.8061 / 33.3 | element 10 |
| 17 | 8.079 | 1.883 | air |  |
| 18 | 8.267 | 2.364 | 1.48749 / 70.4 | element 11, asphere |
| 19 | -13.748 | d19 | air |  |
| 20 | infinity | 1.98 | 1.5168 / 64.2 | filter or cover glass |
| 21 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.06563 | -2.49787E-06 | 1.31109E-08 | -2.07098E-10 | 7.80637E-13 |
| 6 | 117.23187 | 1.94059E-04 | -3.8947E-06 | 6.63457E-08 | -6.24076E-10 |
| 18 | -2.7548 | 1.24489E-05 | 1.01915E-05 | -8.16729E-07 | 2.67482E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.899 | mm | 0.023596 | printed | table 15 |
| f_2 | focal length | position 2 | 11.108 | mm | 0.044432 | printed | table 15 |
| f_3 | focal length | position 3 | 23.611 | mm | 0.094444 | printed | table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and half field: the text prints the ranges, wide end to long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
