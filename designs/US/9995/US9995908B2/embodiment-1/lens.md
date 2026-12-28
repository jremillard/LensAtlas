# Miniature camera lens, 4 elements, 3.3 mm, f/2.06

- lens: US9995908B2/embodiment-1
- source: US9995908B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.06
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.3 mm at f/2.06, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.183 | air | stop |
| 2 | 1.603 | 0.707 | 1.544 / 55.9 | element 1, asphere |
| 3 | 18.783 | 0.385 | air | asphere |
| 4 | -2.024 | 0.341 | 1.66 / 20.4 | element 2, asphere |
| 5 | -10.356 | 0.061 | air | asphere |
| 6 | infinity | 0.15 | air |  |
| 7 | 1.939 | 0.459 | 1.544 / 55.9 | element 3, asphere |
| 8 | infinity | 0.531 | air | asphere |
| 9 | 1.51 | 0.45 | 1.535 / 55.8 | element 4, asphere |
| 10 | 0.947 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.324 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3672 | -2.4943E-02 | 3.8686E-01 | -1.5985E+00 | 3.0879E+00 | -3.0551E+00 | 1.1559E+00 | 0 |
| 3 | 45.221 | -1.5127E-01 | 2.5294E-01 | -1.2711E+00 | 2.2255E+00 | -1.8188E+00 | 5.6725E-01 | 0 |
| 4 | -27.342 | -8.0643E-01 | 1.5819E+00 | -3.1852E+00 | 5.3358E+00 | -4.4747E+00 | 1.4006E+00 | 0 |
| 5 | -67.635 | -4.7233E-01 | 3.4403E-01 | 6.0527E-01 | -1.5083E+00 | 1.6395E+00 | -6.4596E-01 | 0 |
| 7 | -4.6766 | -9.5238E-02 | -2.6356E-01 | 5.971E-01 | -5.8762E-01 | 3.14E-01 | -9.0022E-02 | 1.0952E-02 |
| 8 | 0 | 8.0427E-02 | -3.6992E-01 | 4.5983E-01 | -2.9297E-01 | 1.0514E-01 | -2.0384E-02 | 1.6476E-03 |
| 9 | -3.6958 | -3.5254E-01 | 2.2819E-02 | 1.0726E-01 | -5.6376E-02 | 1.2923E-02 | -1.4521E-03 | 6.513E-05 |
| 10 | -3.4329 | -2.2334E-01 | 9.4139E-02 | -2.3562E-02 | 2.6692E-03 | 1.4033E-04 | -6.1356E-05 | 3.9444E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.57 | mm | 0.0286 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
