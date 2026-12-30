# Zoom lens of a digital camera, 12 elements, 5.8 to 17.3 mm, f/2.71 to 3.88

- lens: US6924938B2/example-2-1-table-29
- source: US6924938B2
- example: Example 2-1, table 29
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 17.3
- f_number: 2.71 to 3.88
- half_field_deg: 40.98 to 14.65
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
| 1 | 5.8 | 2.71 | 40.98 | 1.2 | 14.95 | 7.24 | 2 | 0.995536 |
| 2 | 11.6 | not given | not given | 11.32 | 4.83 | 3.95 | 5.3 | 0.987593 |
| 3 | 17.3 | 3.88 | 14.65 | 15.14 | 1.01 | 1 | 8.25 | 0.977547 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 47.947 | 4 | 1.7725 / 49.62 | element 2 |
| 3 | 777.8 | 0.1 | air |  |
| 4 | 34 | 3.13 | 1.62299 / 58.12 | element 3 |
| 5 | 174.44 | d5 | air |  |
| 6 | -86.538 | 1 | 1.697 / 48.51 | element 4, asphere |
| 7 | 7.654 | 5 | air |  |
| 8 | -12.1 | 3.5 | 1.51742 / 52.15 | element 5 |
| 9 | 19.645 | 3.22 | 1.7495 / 35.04 | element 6 |
| 10 | -23.799 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 11.864 | 3.1 | 1.744 / 44.72 | element 7, asphere |
| 13 | -214.33 | 1.25 | air |  |
| 14 | 16.47 | 0.8 | 1.7552 / 27.53 | element 8 |
| 15 | 7.8 | 4.5 | 1.5168 / 64.2 | element 9 |
| 16 | -124 | 0.8 | 1.7552 / 27.53 | element 10 |
| 17 | 8.71 | 0.61 | air |  |
| 18 | 17.585 | 2.25 | 1.62041 / 60.34 | element 11 |
| 19 | -34.112 | d19 | air |  |
| 20 | 10.92 | 2.53 | 1.48749 / 70.44 | element 12, asphere |
| 21 | 100 | 3.16 | air |  |
| 22 | infinity | 3.26 | 1.5168 / 64.2 | filter or cover glass |
| 23 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.12052E-04 | -8.10477E-07 | 4.6247E-09 | -1.54132E-11 |
| 12 | 0 | -7.35995E-05 | 7.34774E-08 | -6.37395E-09 | -1.28077E-12 |
| 20 | 0 | -6.86256E-05 | 2.33037E-06 | -9.0205E-08 | 1.62904E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.05 | printed | table 30 |
| f_2 | focal length | position 2 | 11.6 | mm | 0.05 | printed | table 30 |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | table 30 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The eighth-power term of surface 6 is printed 4.62470x10^-5. It is read as 4.6247E-09: the sister
  examples have 2.3E-09 to 7.9E-09, and with it the rays at the long end come together at full
  aperture (0.04 waves on the axis against 0.43).
- The sum of d11, d19 and the distance to the image is nearly the same at all positions: stop and
  image stay in place while zooming.
- F-number and half field: the text prints the ranges, wide end to long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
