# Miniature camera lens, 4 elements, 1.039 mm, f/1.4

- lens: US10088651B2/embodiment-6
- source: US10088651B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.039
- f_number: 1.4
- half_field_deg: 44.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.039 mm at
f/1.4, with a half field of 44.04 degrees.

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
- Half field: 44.0354 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 0.870537963 | 0.208 | 1.545 / 55.96 | element 1, asphere |
| 3 | 40.33759055 | -0.01 | air | asphere |
| 4 | infinity | 0.118 | air |  |
| 5 | 7.658658949 | 0.17 | 1.642 / 22.46 | element 2, asphere |
| 6 | 5.772027371 | 0.049 | air | asphere |
| 7 | -1.153803322 | 0.35 | 1.545 / 55.96 | element 3, asphere |
| 8 | -0.251943754 | 0.03 | air | asphere |
| 9 | 41.40439786 | 0.172 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.372940134 | 0.152 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.13 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5363399 | 9.000076E-01 | -2.648097E+01 | 2.073678E+02 | -7.249114E+02 | -2.971076E+02 | 0 | 0 |
| 3 | 0.0000003835313 | -8.233877E-01 | -6.904249E+00 | 3.94867E+00 | 3.020193E+02 | -1.878272E+03 | 0 | 0 |
| 5 | -90 | -5.372092E+00 | 1.389817E+02 | -2.857772E+03 | 2.979941E+04 | -1.514724E+05 | 2.992026E+05 | 0 |
| 6 | -28.02215 | -1.560763E+00 | 7.574107E+01 | -1.150671E+03 | 7.808788E+03 | -2.594639E+04 | 3.415806E+04 | 0 |
| 7 | -1.051471 | -1.84002E-01 | 1.1857E+02 | -1.83728E+03 | 1.365275E+04 | -5.701018E+04 | 1.319736E+05 | -1.327236E+05 |
| 8 | -4.593213 | -2.211643E+00 | 1.358605E+02 | -4.476085E+03 | 7.669061E+04 | -7.72352E+05 | 4.751543E+06 | -1.755577E+07 |
| 9 | -22.77154 | 1.560227E+01 | -3.042247E+02 | 3.147881E+03 | -2.044915E+04 | 8.507421E+04 | -2.28531E+05 | 3.92635E+05 |
| 10 | -0.8036488 | -7.539754E+00 | 3.277448E+01 | -1.314615E+02 | 3.910479E+02 | -9.556368E+02 | 1.938372E+03 | -2.879042E+03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 3.579891E+07 | -3.094006E+07 |
| 9 | -4.090689E+05 | 2.056724E+05 |
| 10 | 2.562386E+03 | -9.943657E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.03868 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.627 | mm | 0.013 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -37.508 | mm | 0.3 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.519 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.582 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -37.8299): printed focal lengths are computed at the
  555 nm reference wavelength; the table's low-Abbe index is a d-line value.
