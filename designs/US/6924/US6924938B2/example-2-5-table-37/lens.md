# Zoom lens of a digital camera, 12 elements, 5.8 to 17.3 mm, f/2.81 to 4.2

- lens: US6924938B2/example-2-5-table-37
- source: US6924938B2
- example: Example 2-5, table 37
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 17.3
- f_number: 2.81 to 4.2
- half_field_deg: 40.9 to 14.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a digital camera, by Ricoh, with 4 groups and 3 aspheric surfaces. Three lenses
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d19 | bf |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.81 | 40.9 | 1.2 | 10.5 | 6.02 | 2 | 3.310427 |
| 2 | 11.6 | not given | not given | 8.3 | 3.4 | 3.39 | 2.49 | 5.437871 |
| 3 | 17.3 | 4.2 | 14.7 | 10.7 | 1 | 1 | 2.27 | 8.034235 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 47.947 | 3.47 | 1.7725 / 49.62 | element 2 |
| 3 | 777.8 | 0.1 | air |  |
| 4 | 25 | 3.4 | 1.62041 / 60.34 | element 3 |
| 5 | 80.692 | d5 | air |  |
| 6 | 47.194 | 1 | 1.71736 / 29.5 | element 4, asphere |
| 7 | 5.735 | 3.8 | air |  |
| 8 | -15.615 | 1 | 1.5168 / 64.2 | element 5 |
| 9 | 7.676 | 3.03 | 1.7552 / 27.53 | element 6 |
| 10 | -591 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 10.48 | 3.64 | 1.62041 / 60.34 | element 7, asphere |
| 13 | -19.154 | 0.1 | air |  |
| 14 | 11.513 | 0.8 | 1.71736 / 29.5 | element 8 |
| 15 | 7.087 | 4.89 | 1.5168 / 64.2 | element 9 |
| 16 | -27 | 0.8 | 1.7552 / 27.53 | element 10 |
| 17 | 6.348 | 0.5 | air |  |
| 18 | 9.108 | 2.4 | 1.48749 / 70.44 | element 11 |
| 19 | -130.567 | d19 | air |  |
| 20 | 11.607 | 2.04 | 1.60342 / 38.01 | element 12, asphere |
| 21 | 30 | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.23322E-05 | -1.06487E-06 | 1.53041E-08 | -1.05107E-10 |
| 12 | 0 | -2.36271E-04 | 8.22279E-07 | -2.66532E-08 | 1.51637E-10 |
| 20 | 0 | -2.13837E-04 | 1.02617E-05 | -4.96891E-07 | 1.33335E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.05 | printed | table 38 |
| f_2 | focal length | position 2 | 11.6 | mm | 0.05 | printed | table 38 |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | table 38 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sum of d11, d19 and the distance to the image is nearly the same at all positions: stop and
  image stay in place while zooming.
- This table has no filter in front of the image.
- F-number and half field: the text prints the ranges, wide end to long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
