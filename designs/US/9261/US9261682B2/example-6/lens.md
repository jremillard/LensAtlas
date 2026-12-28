# Camera lens, 15 elements, 40.8 mm, f/2.88

- lens: US9261682B2/example-6
- source: US9261682B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.8
- f_number: 2.88
- half_field_deg: 14.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Zoom lens". It has 15 elements and 4 aspheric
surfaces. The focal length is 40.8 mm at f/2.88, with a half field of 14.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.1028 | 2.3 | 1.90366 / 31.32 | element 1 |
| 2 | 50.5589 | 0.77 | air |  |
| 3 | 50.286 | 9.56 | 1.497 / 81.54 | element 2 |
| 4 | -268.1012 | 0.15 | air |  |
| 5 | 50.9358 | 7.09 | 1.497 / 81.54 | element 3 |
| 6 | 435.6754 | 1 | air |  |
| 7 | 135.7187 | 4.83 | 1.91082 / 35.25 | element 4 |
| 8 | -44.3532 | 1.6 | 1.6968 / 55.53 | element 5 |
| 9 | 22.022 | 2.51 | 1.92286 / 18.9 | element 6 |
| 10 | 27.5103 | 4.81 | air |  |
| 11 | -33.5645 | 1.5 | 1.91082 / 35.25 | element 7 |
| 12 | 96.0071 | 36.772 | air |  |
| 13 | infinity | 1.25 | air | stop |
| 14 | 25.2663 | 4.02 | 1.72 / 41.98 | element 8 |
| 15 | 63.0228 | 4.62 | air |  |
| 16 | 21.6993 | 5.14 | 1.497 / 81.54 | element 9 |
| 17 | 917.3736 | 0.21 | air |  |
| 18 | 150.9604 | 1.3 | 1.90366 / 31.32 | element 10 |
| 19 | 21.4446 | 0.72 | air |  |
| 20 | 22.879 | 3.3 | 1.497 / 81.54 | element 11 |
| 21 | 43.6271 | 0.77 | air |  |
| 22 | 16.1524 | 4.84 | 1.58313 / 59.38 | element 12, asphere |
| 23 | -150.0281 | 2.324 | air | asphere |
| 24 | -89.8561 | 1.2 | 1.8061 / 40.92 | element 13 |
| 25 | 16.2721 | 3.341 | air | asphere |
| 26 | 47.5311 | 2.07 | 1.92286 / 20.88 | element 14 |
| 27 | 96.4449 | 7.492 | air |  |
| 28 | 198.8617 | 3.43 | 1.7432 / 49.34 | element 15 |
| 29 | -54.0459 | 29.525 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0.6222 | -3.8497E-05 | 1.9927E-09 | -1.5528E-09 | 7.7231E-12 |
| 23 | 0 | 4.4637E-05 | 1.4329E-07 | -1.6623E-09 | 1.9521E-11 |
| 25 | -1.0646 | 4.2772E-06 | -9.2262E-09 | -1.0765E-10 | 0 |
| 29 | 4.7637 | 3.1439E-06 | 7.8968E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.8 | mm | 0.163 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 32.96 | mm | 0.132 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.78 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
