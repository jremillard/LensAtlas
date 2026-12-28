# Wide-angle lens, 7 elements, 3.369 mm, f/1.6

- lens: US10502933B2/embodiment-4
- source: US10502933B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.369
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.369 mm at
f/1.6, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.53465975 | 1.732 | 2.001 / 29.13 | element 1, asphere |
| 2 | 7.895641835 | 9.378 | air | asphere |
| 3 | -68.46506975 | 1.463 | 1.702 / 41.15 | element 2, asphere |
| 4 | 8.190388033 | 2.487 | air | asphere |
| 5 | 27.54936977 | 18.545 | 2.002 / 19.32 | element 3, asphere |
| 6 | -66.13224074 | 6.603 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 20.68817509 | 2.478 | 1.497 / 81.56 | element 4, asphere |
| 9 | -10.83858406 | 0.218 | air | asphere |
| 10 | 8.984929816 | 4.354 | 1.497 / 81.56 | element 5, asphere |
| 11 | -19.13849739 | 0.531 | air | asphere |
| 12 | 41.4887939 | 1.565 | 2.002 / 19.32 | element 6, asphere |
| 13 | 6.552024662 | 1.421 | air | asphere |
| 14 | 27.43112034 | 6.412 | 1.487 / 70.44 | element 7, asphere |
| 15 | -10.77055437 | 0.611 | air | asphere |
| 16 | infinity | 1 | 1.517 / 64.2 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.415516 | 5.005216E-06 | 0 | 0 | 0 |
| 2 | -0.2043627 | -2.497868E-05 | 0 | 0 | 0 |
| 3 | 0 | 1.163338E-04 | -1.135504E-06 | 1.971134E-09 | 2.648258E-11 |
| 4 | 0 | -1.029252E-04 | -1.622858E-07 | -7.896455E-08 | 6.247517E-10 |
| 5 | 0 | -2.878851E-05 | -1.941732E-07 | 0 | 0 |
| 6 | 0 | 2.259564E-05 | -3.396594E-07 | 0 | 0 |
| 8 | 0 | 8.050329E-05 | -4.92482E-06 | 0 | 0 |
| 9 | 0 | 2.544076E-04 | -1.776479E-06 | 0 | 0 |
| 10 | 0 | -2.800232E-04 | -3.721655E-06 | 0 | 0 |
| 11 | 0 | -2.016346E-04 | 3.581189E-07 | 0 | 0 |
| 12 | 0 | -1.080235E-04 | 1.665651E-06 | 0 | 0 |
| 13 | 0 | -2.343676E-04 | 3.183615E-06 | 0 | 0 |
| 14 | 0 | -4.070383E-05 | 2.258674E-05 | -1.468302E-06 | 3.93662E-08 |
| 15 | 0 | 9.879287E-04 | -8.401761E-06 | -1.215394E-07 | -3.464589E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3691 | mm | 0.0135 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.872 | mm | 0.119 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.3 | mm | 0.0824 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.363 | mm | 0.171 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.659 | mm | 0.117 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.939 | mm | 0.104 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.874 | mm | 0.063 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.746 | mm | 0.134 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 21.5435), `f_element6` (calculated -7.94335): printed
  element focal length is 1-2% off for the high-index, high-dispersion glass; apparently computed at
  another wavelength than the listed index.
