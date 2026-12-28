# Miniature camera lens, 6 elements, 5.375 mm, f/1.75

- lens: US11314046B2/embodiment-1
- source: US11314046B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.375
- f_number: 1.75
- half_field_deg: 36.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.375 mm at f/1.75, with a half field
of 36.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.285 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.571 | air | stop in the patent, stop |
| 2 | 2.214 | 1.071 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 5.366 | 0.065 | air | 2 in the patent, asphere |
| 4 | 5.27 | 0.652 | 1.6701 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.107 | 0.402 | air | 4 in the patent, asphere |
| 6 | 24.127 | 0.421 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -15.489 | 0.36 | air | 6 in the patent, asphere |
| 8 | -9.876 | 0.385 | 1.6449 / 22.54 | 7 in the patent, element 4, asphere |
| 9 | -194.624 | 0.341 | air | 8 in the patent, asphere |
| 10 | 8.733 | 0.696 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -2.55 | 0.396 | air | 10 in the patent, asphere |
| 12 | -4.662 | 0.581 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 2.396 | 0.497 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.368 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3626 | 1.8708E-03 | 3.2365E-03 | -3.8837E-03 | 2.9064E-03 | -4.7303E-04 | -8.2095E-04 | 6.1057E-04 |
| 3 | -32.288 | -3.258E-02 | 2.1683E-02 | -4.2123E-03 | -1.7061E-02 | 2.8786E-02 | -2.5144E-02 | 1.2841E-02 |
| 4 | -8.7054 | -4.692E-02 | 2.9321E-02 | -7.5993E-03 | -6.42E-03 | 1.1063E-02 | -9.3392E-03 | 4.9545E-03 |
| 5 | 6.5508 | -1.7061E-02 | 5.8504E-03 | 2.1847E-03 | -6.3297E-03 | 6.0693E-03 | -3.5993E-03 | 1.3046E-03 |
| 6 | -61.187 | -3.2446E-02 | -3.9333E-03 | 2.4737E-02 | -1.0778E-01 | 1.9717E-01 | -2.0803E-01 | 1.2827E-01 |
| 7 | -499.93 | -5.5335E-02 | 1.2581E-03 | 3.8735E-02 | -1.1676E-01 | 1.5531E-01 | -1.2151E-01 | 5.7147E-02 |
| 8 | -200.1 | -1.0403E-01 | 4.0316E-02 | -3.6116E-02 | 4.2812E-02 | -4.755E-02 | 3.3722E-02 | -1.301E-02 |
| 9 | 212.73 | -8.3476E-02 | 1.836E-02 | -7.1663E-03 | 8.1415E-03 | -8.8028E-03 | 5.5247E-03 | -1.7747E-03 |
| 10 | -200 | 2.5474E-02 | -3.2417E-02 | 1.2975E-02 | 7.2937E-04 | -3.3557E-03 | 1.6248E-03 | -3.9151E-04 |
| 11 | -1.6719 | 5.3607E-02 | -2.7795E-02 | 4.1219E-03 | 4.632E-03 | -2.7091E-03 | 6.3019E-04 | -7.4318E-05 |
| 12 | 0.26658 | -6.7188E-02 | 3.7422E-03 | 9.0192E-03 | -3.1471E-03 | 5.2184E-04 | -5.0493E-05 | 2.92E-06 |
| 13 | -9.6777 | -5.5774E-02 | 2.0014E-02 | -5.2667E-03 | 9.5874E-04 | -1.1654E-04 | 8.7021E-06 | -3.5505E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.7346E-04 | 1.7731E-05 |
| 3 | -3.5995E-03 | 4.2704E-04 |
| 4 | -1.4848E-03 | 1.8917E-04 |
| 5 | -2.6184E-04 | 2.1166E-05 |
| 6 | -4.3089E-02 | 6.0953E-03 |
| 7 | -1.4906E-02 | 1.6529E-03 |
| 8 | 2.5125E-03 | -1.9287E-04 |
| 9 | 2.7469E-04 | -1.6164E-05 |
| 10 | 4.8214E-05 | -2.3762E-06 |
| 11 | 4.3401E-06 | -9.7224E-08 |
| 12 | -9.3903E-08 | 1.2952E-09 |
| 13 | 6.1813E-09 | -9.1097E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.375 | mm | 0.0215 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.285 deg | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
