# Camera lens, 7 elements, 27.439 mm, f/1.4

- lens: US10162157B2/embodiment-2
- source: US10162157B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.439
- f_number: 1.4
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 27.439 mm at
f/1.4, with a half field of 15 degrees.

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
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -4.237 | air | stop |
| 2 | 12.71550355 | 5.401 | 1.565 / 58 | element 1, asphere |
| 3 | 39.38397213 | 0.05 | air | asphere |
| 4 | 9.96615671 | 4.504 | 1.565 / 58 | element 2, asphere |
| 5 | 22.52024607 | 0.397 | air | asphere |
| 6 | 25.15689053 | 1.042 | 1.661 / 20.4 | element 3, asphere |
| 7 | 7.376921867 | 2.775 | air | asphere |
| 8 | 7.010456919 | 1.311 | 1.514 / 56.8 | element 4, asphere |
| 9 | 6.868711245 | 3.899 | air | asphere |
| 10 | -52.24612554 | 2.469 | 1.661 / 20.4 | element 5, asphere |
| 11 | -10.24765664 | 0.05 | air | asphere |
| 12 | -16.46230662 | 1.502 | 1.583 / 30.2 | element 6, asphere |
| 13 | 201.3844149 | 0.354 | air | asphere |
| 14 | -60.33682163 | 2.393 | 1.65 / 21.4 | element 7, asphere |
| 15 | -424.122783 | 0.1 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 2.548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.06838642 | 1.005574E-06 | -1.799939E-07 | -1.322315E-10 | -1.221323E-11 |
| 3 | -18.1319 | -3.684068E-05 | -7.219344E-08 | 1.113901E-09 | -1.661247E-12 |
| 4 | 0.1189616 | -8.707148E-05 | -2.176949E-07 | -3.488997E-09 | 2.205674E-11 |
| 5 | 3.229629 | -8.743023E-05 | 1.934756E-06 | 7.66691E-09 | -2.644296E-10 |
| 6 | 0.5886526 | -6.522702E-05 | 7.679094E-07 | 1.49582E-08 | -2.286171E-10 |
| 7 | 0.4337356 | -6.318582E-05 | -1.149427E-06 | -7.985208E-08 | -1.239937E-10 |
| 8 | -0.1033532 | -9.46129E-04 | -5.373326E-06 | -3.212543E-08 | -5.715255E-12 |
| 9 | -0.582018 | -9.77037E-04 | -1.14604E-05 | 1.108083E-07 | -4.81048E-09 |
| 10 | 26.27258 | -8.520678E-04 | -2.086374E-05 | -7.353836E-07 | 2.233435E-08 |
| 11 | -1.918193 | -4.961656E-04 | -3.779103E-06 | -1.965945E-08 | 4.851268E-09 |
| 12 | 2.846459 | -1.440441E-04 | 1.05078E-05 | -4.417302E-09 | -8.96448E-09 |
| 13 | -50 | -4.881648E-05 | -6.246898E-06 | -4.825865E-08 | 3.089499E-10 |
| 14 | 47.36034 | -1.717491E-04 | -1.812971E-06 | 5.743826E-08 | 2.303254E-11 |
| 15 | 50 | -8.231995E-04 | 4.46144E-07 | 6.309398E-08 | -1.309448E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.4388 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 30.87 | mm | 0.247 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 27.919 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.029 | mm | 0.128 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 306.817 | mm | 2.45 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.679 | mm | 0.149 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -25.882 | mm | 0.207 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -107.603 | mm | 0.861 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated -16.1677), `f_element5` (calculated 18.8452),
  `f_element7` (calculated -108.503): printed focal lengths are computed at the 555 nm reference
  wavelength; the table's low-Abbe index is a d-line value.
