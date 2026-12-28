# Miniature camera lens, 5 elements, 5.93 mm, f/2.45

- lens: US10890738B2/embodiment-8
- source: US10890738B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.93
- f_number: 2.45
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.93 mm at f/2.45, with a half field of 23.8 degrees.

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
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.536 | air | stop |
| 2 | 1.585 | 0.787 | 1.545 / 56.1 | element 1, asphere |
| 3 | 34.441 | 0.261 | air | asphere |
| 4 | 11.747 | 0.22 | 1.669 / 19.5 | element 2, asphere |
| 5 | 3.223 | 0.282 | air | asphere |
| 6 | infinity | 0.01 | air |  |
| 7 | -5.827 | 0.23 | 1.614 / 26 | element 3, asphere |
| 8 | -24.297 | 1.025 | air | asphere |
| 9 | -10.319 | 0.478 | 1.669 / 19.5 | element 4, asphere |
| 10 | -4.358 | 0.526 | air | asphere |
| 11 | -5.62 | 0.3 | 1.544 / 56 | element 5, asphere |
| 12 | 7.915 | 0.6 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30513 | 9.0182E-03 | 4.4177E-03 | 1.4481E-03 | -3.0733E-03 | 2.3379E-03 | 0 | 0 |
| 3 | -83.492 | 3.53E-02 | -2.3502E-02 | 6.7623E-03 | 1.1006E-02 | -5.9727E-03 | 0 | 0 |
| 4 | 90 | 3.8886E-02 | -1.7032E-03 | -9.5662E-02 | 3.6821E-01 | -3.9092E-01 | 1.2314E-01 | 0 |
| 5 | -2.775 | 4.0179E-02 | 8.7337E-02 | -2.1392E-01 | 8.7175E-01 | -6.2948E-01 | 0 | 0 |
| 7 | -88.916 | 4.7016E-02 | 1.7642E-01 | -1.7024E-01 | 4.7107E-01 | -4.3099E-01 | 8.3509E-02 | 0 |
| 8 | -44.543 | 1.5337E-01 | 1.1634E-01 | -9.3461E-02 | 6.3407E-02 | 5.2193E-02 | -8.598E-02 | 0 |
| 9 | 12.103 | 2.766E-02 | -2.7222E-02 | 2.6134E-02 | -1.0248E-02 | 1.7265E-04 | 8.6035E-04 | -1.5668E-04 |
| 10 | -41.255 | -4.2356E-02 | 4.9978E-03 | 1.3179E-02 | -3.3012E-03 | -1.7299E-03 | 8.744E-04 | -1.075E-04 |
| 11 | -0.19324 | -1.8482E-01 | 2.9587E-03 | 8.6839E-02 | -5.4176E-02 | 1.5616E-02 | -2.2239E-03 | 1.2502E-04 |
| 12 | 2.5261 | -1.9194E-01 | 7.6628E-02 | -1.1449E-02 | -2.7637E-03 | 1.5667E-03 | -2.9536E-04 | 2.2454E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.93 | mm | 0.0237 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.71 | mm | 0.0537 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.55 | mm | 0.1 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.93 | mm | 0.0874 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.99 | mm | 0.0479 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
