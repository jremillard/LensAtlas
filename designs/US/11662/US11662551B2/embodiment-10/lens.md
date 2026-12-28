# Miniature camera lens, 4 elements, 2.5 mm, f/2.2

- lens: US11662551B2/embodiment-10
- source: US11662551B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 2.2
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.5 mm at f/2.2, with a half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.217 | air | stop |
| 2 | 0.834 | 0.528 | 1.515 / 56.6 | element 1, asphere |
| 3 | 3.044 | 0.073 | air | asphere |
| 4 | 5.533 | 0.19 | 1.705 / 14 | element 2, asphere |
| 5 | 2.695 | 0.103 | air | asphere |
| 6 | infinity | 0.122 | air |  |
| 7 | -64.663 | 0.352 | 1.698 / 16.3 | element 3, asphere |
| 8 | 14.29 | 0.28 | air | asphere |
| 9 | 1.41 | 0.472 | 1.559 / 40.4 | element 4, asphere |
| 10 | 1.055 | 0.3 | air | asphere |
| 11 | infinity | 0.11 | 1.517 / 64.2 |  |
| 12 | infinity | 0.266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.97323 | 1.0672E-01 | 1.3641E+00 | -8.6971E+00 | 3.0697E+01 | -4.7696E+01 | 2.3746E+01 | 0 |
| 3 | 23.658 | -3.0258E-01 | 2.1364E+00 | -2.1697E+01 | 9.7932E+01 | -1.5268E+02 | -2.9026E+01 | 0 |
| 4 | 65.424 | -3.4332E-01 | 3.4012E+00 | -2.4619E+01 | 1.0303E+02 | -1.4802E+02 | -3.3107E+01 | 0 |
| 5 | 9.117 | -1.3472E-01 | 9.9311E-01 | 4.0601E+00 | -4.2578E+01 | 1.6582E+02 | -1.9638E+02 | 0 |
| 7 | -90 | -6.8277E-01 | 3.3801E+00 | -3.6384E+01 | 2.7893E+02 | -1.3982E+03 | 3.7798E+03 | -4.2606E+03 |
| 8 | -79.074 | -9.7471E-01 | 4.0196E+00 | -1.3257E+01 | 2.9285E+01 | -3.6853E+01 | 2.2691E+01 | -4.997E+00 |
| 9 | -7.2111 | -1.3787E+00 | 3.247E+00 | -7.9143E+00 | 1.4694E+01 | -1.6222E+01 | 1.0158E+01 | -3.3564E+00 |
| 10 | -2.8691 | -9.416E-01 | 1.7795E+00 | -2.7886E+00 | 2.9366E+00 | -1.9434E+00 | 7.5315E-01 | -1.4683E-01 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 4.5468E-01 |
| 10 | 9.5841E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.06 | mm | 0.0165 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.74 | mm | 0.134 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.29 | mm | 0.114 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
