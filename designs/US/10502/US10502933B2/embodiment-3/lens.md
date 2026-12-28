# Wide-angle lens, 7 elements, 4.665 mm, f/1.6

- lens: US10502933B2/embodiment-3
- source: US10502933B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.665
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 4.665 mm at
f/1.6, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.87773608 | 0.734 | 2.001 / 29.13 | element 1, conic |
| 2 | 7.525338636 | 7.03 | air | conic |
| 3 | -14.01928645 | 15.48 | 2.002 / 19.32 | element 2, asphere |
| 4 | -13.35236717 | 5.668 | air | asphere |
| 5 | infinity | 2.398 | air | stop |
| 6 | 33.83858873 | 4.776 | 1.517 / 64.2 | element 3, asphere |
| 7 | -7.992652506 | 0.229 | air | asphere |
| 8 | -24.75687104 | 2.554 | 2.002 / 19.32 | element 4, asphere |
| 9 | 13.44578513 | 0.401 | air | asphere |
| 10 | 19.01331691 | 2.765 | 1.517 / 64.2 | element 5, asphere |
| 11 | -17.75918235 | 6.469 | air | asphere |
| 12 | 10.90509822 | 5.107 | 1.731 / 40.5 | element 6, asphere |
| 13 | -112.1544402 | 1.316 | air | asphere |
| 14 | -14.96225569 | 2.587 | 1.821 / 24.06 | element 7, asphere |
| 15 | -21.60690687 | 1.297 | air | asphere |
| 16 | infinity | 1.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.666 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.038473 | 0 | 0 | 0 | 0 |
| 2 | 0.3263032 | 0 | 0 | 0 | 0 |
| 3 | 1.730655 | 5.910836E-05 | -5.592292E-07 | 3.401277E-08 | 0 |
| 4 | 0.04464327 | 5.202189E-05 | 1.34632E-07 | 9.770012E-10 | -8.329091E-12 |
| 6 | -43.8953 | -5.0201E-05 | -1.026106E-05 | 6.166745E-07 | -1.855564E-08 |
| 7 | -0.3024805 | 6.248803E-04 | -1.014509E-05 | -1.517314E-07 | 0 |
| 8 | 0 | 1.539911E-04 | -6.796946E-06 | -1.946787E-07 | 0 |
| 9 | 0 | -2.201098E-04 | -4.711901E-06 | -1.119655E-08 | 0 |
| 10 | 0 | -9.938403E-05 | -8.412099E-07 | -1.490267E-07 | 0 |
| 11 | 0 | -7.126291E-05 | -2.093408E-07 | -1.439215E-07 | 0 |
| 12 | 0 | 1.03827E-04 | -3.648193E-07 | 8.142455E-09 | 0 |
| 13 | 0 | 2.445197E-04 | 6.37788E-07 | -3.799621E-08 | 0 |
| 14 | 0 | 1.275777E-03 | -3.578605E-05 | 4.108349E-07 | -1.879549E-09 |
| 15 | 0 | 2.045753E-03 | -4.615934E-05 | 2.427116E-07 | 8.70823E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.665 | mm | 0.0187 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.066 | mm | 0.0805 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.569 | mm | 0.181 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.062 | mm | 0.104 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.511 | mm | 0.0681 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.299 | mm | 0.146 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.918 | mm | 0.111 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -72.433 | mm | 0.579 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated 22.2014), `f_element4` (calculated -8.41447): printed
  element focal length is 1-2% off for the high-index, high-dispersion glass; apparently computed at
  another wavelength than the listed index.
