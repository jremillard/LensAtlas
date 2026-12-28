# Miniature camera lens, 6 elements, 2.8 mm, f/2.05

- lens: US10073249B2/embodiment-10
- source: US10073249B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.05
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 2.8 mm at f/2.05, with a half field of 44.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.777 | 0.621 | 1.634 / 23.8 | element 1, asphere |
| 2 | 2.385 | 0.17 | air | asphere |
| 3 | infinity | -0.12 | air | stop |
| 4 | 1.67 | 0.431 | 1.544 / 56 | element 2, asphere |
| 5 | 8.635 | 0.315 | air | asphere |
| 6 | -18.28 | 0.251 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.578 | 0.1 | air | asphere |
| 8 | -1.735 | 0.579 | 1.544 / 56 | element 4, asphere |
| 9 | -0.949 | 0.1 | air | asphere |
| 10 | -0.807 | 0.612 | 1.535 / 55.8 | element 5, asphere |
| 11 | -0.771 | 0.03 | air | asphere |
| 12 | 2.469 | 0.596 | 1.639 / 23.5 | element 6, asphere |
| 13 | 0.828 | 0.55 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.928 | 2.1411E-02 | 7.9495E-03 | -5.194E-03 | 4.7991E-03 | -7.8517E-04 | 0 | 0 |
| 2 | -3.688 | 5.1158E-02 | 1.083E-01 | -1.2123E-01 | 3.4677E-01 | 9.0698E-05 | 0 | 0 |
| 4 | -0.98984 | -3.9717E-02 | 1.8533E-01 | -3.7656E-01 | 2.8087E-01 | 5.1214E-01 | -8.4253E-01 | 0 |
| 5 | -50 | -4.0661E-02 | -5.4123E-01 | 1.8426E+00 | -5.2065E+00 | 6.649E+00 | -3.7835E+00 | 0 |
| 6 | 1 | -3.2125E-01 | 3.5969E-01 | -3.486E+00 | 8.9775E+00 | -1.4236E+01 | 7.866E+00 | 0 |
| 7 | 1 | -1.922E-01 | 3.5078E-01 | -1.0708E+00 | 1.6695E+00 | -1.3783E+00 | 5.2781E-01 | 0 |
| 8 | -4.2752 | -1.0616E-01 | 2.1664E-01 | 1.0763E-01 | -3.71E-01 | 2.4863E-01 | -6.4347E-02 | 0 |
| 9 | -3.5814 | -4.7958E-01 | 1.0699E+00 | -1.1006E+00 | 4.7726E-01 | -5.0907E-02 | 0 | 0 |
| 10 | -1.9183 | -3.3643E-01 | 1.2281E+00 | -1.7421E+00 | 1.4656E+00 | -7.9045E-01 | 2.6947E-01 | -4.3651E-02 |
| 11 | -3.4935 | -3.933E-01 | 6.5227E-01 | -7.8565E-01 | 6.0398E-01 | -2.6561E-01 | 6.0353E-02 | -5.0462E-03 |
| 12 | -1.5033 | -1.9515E-01 | 5.6823E-02 | -1.646E-02 | 2.3273E-03 | -6.2524E-04 | 2.4011E-04 | -3.1037E-06 |
| 13 | -4.4539 | -8.4148E-02 | 3.1629E-02 | -8.9972E-03 | 1.2753E-03 | -3.7641E-05 | -1.2037E-05 | 1.1773E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.35 | mm | 0.0988 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.27 | mm | 0.0182 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
