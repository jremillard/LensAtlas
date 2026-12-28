# Miniature camera lens, 4 elements, 2.76 mm, f/2.31

- lens: US9316809B2/embodiment-6
- source: US9316809B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.31
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
2.76 mm at f/2.31, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.092 | air | stop |
| 2 | 1.471 | 0.702 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.971 | 0.177 | air | asphere |
| 4 | -0.908 | 0.313 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.216 | 0.177 | air | asphere |
| 6 | -29.023 | 0.488 | 1.634 / 23.8 | element 3, asphere |
| 7 | 5.538 | 0.27 | air | asphere |
| 8 | 1.132 | 0.423 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.949 | 0.352 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1469 | 7.6232E-03 | 6.3164E-03 | -9.9391E-01 | 2.0407E+00 | -1.543E+00 | -3.9444E+00 | 3.1711E+00 |
| 3 | -0.31147 | -2.8418E-01 | -4.6027E-01 | 1.5656E+00 | -4.3983E+00 | 1.0518E+01 | -1.3716E+01 | 6.1682E+00 |
| 4 | -3.8912 | -5.8294E-02 | -6.356E-01 | 3.9581E+00 | -8.2983E+00 | 1.2095E+01 | -1.1461E+01 | 4.734E+00 |
| 5 | -13.183 | 2.9955E-01 | -7.1941E-01 | 1.8788E+00 | -7.6061E-01 | -3.342E+00 | 5.575E+00 | -2.4866E+00 |
| 6 | -1 | 8.7921E-01 | -3.4288E+00 | 8.0027E+00 | -1.2385E+01 | 1.0981E+01 | -4.6026E+00 | 3.3332E-01 |
| 7 | -1 | 1.4987E-01 | -3.3043E-01 | 4.1729E-01 | -4.1011E-01 | 2.5678E-01 | -8.7975E-02 | 1.2457E-02 |
| 8 | -5.7896 | -1.8825E-01 | 2.2171E-02 | 4.9551E-02 | -2.4388E-02 | 3.7549E-03 | 9.9793E-05 | -5.6978E-05 |
| 9 | -4.7966 | -1.4835E-01 | 3.5623E-02 | 1.0679E-02 | -1.5763E-02 | 6.0143E-03 | -8.7215E-04 | 3.4841E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.35 | mm | 0.0748 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.3 | mm | 0.0584 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -91.74 | mm | 0.734 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -89.7762): weak meniscus (f4 -91.74); rounded table
  values give -89.8.
