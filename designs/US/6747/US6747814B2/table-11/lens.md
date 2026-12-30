# Camera lens, 5 elements, 5.8 mm, f/3.19

- lens: US6747814B2/table-11
- source: US6747814B2
- example: Table 11, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 3.19
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nidec Copal Corporation from the patent "Wide-angle lens". It has 5 elements and 2
aspheric surfaces. The focal length is 5.8 mm at f/3.19, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.256 | 0.7 | 1.69700 / 48.5 | element 1 |
| 2 | 3.121 | 0.6 | air |  |
| 3 | 16.189 | 1.7 | 1.84666 / 23.8 | element 2 |
| 4 | -8.124 | 0.6 | air |  |
| 5 | infinity | 1.1 | air | stop |
| 6 | -3.469 | 0.7 | 1.84666 / 23.8 | element 3 |
| 7 | 13.791 | 2.5 | 1.69680 / 55.5 | element 4 |
| 8 | -3.435 | 0.15 | air |  |
| 9 | 10.099 | 1.9 | 1.60602 / 57.4 | element 5, asphere |
| 10 | -50.573 | 5.227 | air | asphere |
| 11 | infinity | 2.254 | 1.51680 / 64.2 |  |
| 12 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | -0.31107 | -1.25672E-03 | 3.13431E-05 | -5.99045E-08 | -1.00572E-07 | 0 |
| 10 | 50.40246 | -2.86438E-04 | -4.57305E-05 | 1.32392E-05 | -5.84476E-07 | -2.42376E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.0232 | printed | lens table of Table 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.00 | mm | 0.02 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The image distance fits the printed back focus of 7.71 mm, converted to air, as well.
