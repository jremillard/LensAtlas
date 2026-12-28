# Wide-angle lens, 6 elements, 6.61 mm, f/1.6

- lens: US10082648B2/table-45
- source: US10082648B2
- example: Table 45, TABLE-US-00045 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.61
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 6 aspheric surfaces. The focal length is 6.61 mm at f/1.6, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5 | 3.537 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 2.572 | 2.917 | air | asphere |
| 3 | -7.351 | 2.821 | 1.55332 / 71.7 | element 2, asphere |
| 4 | -6.5 | -0.419 | air | asphere |
| 5 | infinity | 3.199 | air | stop |
| 6 | 20.209 | 3.397 | 1.59282 / 68.6 | element 3 |
| 7 | -9.695 | 0.1 | air |  |
| 8 | 10.378 | 3.815 | 1.59282 / 68.6 | element 4 |
| 9 | -10.378 | 1 | 1.92286 / 20.9 | element 5 |
| 10 | 587.159 | 0.349 | air |  |
| 11 | 16.685 | 2.2 | 1.55332 / 71.7 | element 6, asphere |
| 12 | 224.469 | 3.639 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -1.93345E-04 | -6.60222E-04 | -3.25902E-05 | -1.3879E-06 | 1.30847E-07 | -3.0064E-09 | 2.31405E-11 |
| 2 | -1 | 0 | -2.24645E-03 | 9.65534E-05 | -8.11262E-05 | 1.33573E-05 | -8.61099E-07 | 2.38868E-08 |
| 3 | -1 | 0 | -2.2062E-03 | -6.27326E-06 | 4.17157E-07 | 5.80187E-07 | -4.65725E-08 | 0 |
| 4 | -1 | 0 | -9.71837E-04 | 1.18419E-04 | -3.10838E-05 | 4.44148E-06 | -2.3708E-07 | 0 |
| 11 | 0 | 0 | -5.74002E-04 | 6.78388E-05 | -2.25051E-06 | -1.01473E-08 | 1.55364E-09 | 0 |
| 12 | 0 | 0 | -1.60217E-03 | 1.30989E-04 | -1.6697E-06 | -1.74956E-07 | 6.00202E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.61 | mm | 0.0264 | printed | TABLE-US-00045 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00045 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
