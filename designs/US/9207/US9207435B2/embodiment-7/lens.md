# Miniature camera lens, 5 elements, 3.67 mm, f/2.1

- lens: US9207435B2/embodiment-7
- source: US9207435B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.1
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
3.67 mm at f/2.1, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 1.39 | 0.504 | 1.544 / 55.9 | element 1, asphere |
| 3 | 16.807 | 0.119 | air | asphere |
| 4 | -7.641 | 0.211 | 1.632 / 23.4 | element 2, asphere |
| 5 | 5.208 | 0.298 | air | asphere |
| 6 | 3.494 | 0.298 | 1.607 / 26.6 | element 3, asphere |
| 7 | 6.654 | 0.595 | air | asphere |
| 8 | -5.828 | 0.341 | 1.632 / 23.4 | element 4, asphere |
| 9 | 15.523 | 0.05 | air | asphere |
| 10 | 1.509 | 0.995 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.515 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.011628 | -2.8889E-02 | 1.1835E-01 | -3.8046E-01 | 4.8521E-01 | -3.8541E-01 | 7.8857E-02 | 0 |
| 3 | -1 | -3.0238E-02 | -2.9631E-01 | 1.1598E+00 | -2.2118E+00 | 1.9851E+00 | -6.8082E-01 | 0 |
| 4 | -13.246 | -4.949E-02 | 8.3107E-02 | 7.0936E-01 | -1.8373E+00 | 2.0226E+00 | -7.6155E-01 | 0 |
| 5 | -30 | -2.3407E-02 | 2.4462E-01 | -1.2686E-02 | 4.888E-02 | -4.1231E-01 | 4.9115E-01 | 0 |
| 6 | -0.55124 | -1.9597E-01 | -1.9694E-01 | -8.8463E-02 | 3.119E+00 | -9.0502E+00 | 1.03E+01 | -4.1666E+00 |
| 7 | 5 | -1.2376E-01 | -1.4439E-02 | -8.5592E-01 | 2.988E+00 | -4.5461E+00 | 3.3046E+00 | -9.0365E-01 |
| 8 | -29.568 | 4.0402E-01 | -7.6778E-01 | 7.9119E-01 | -5.9476E-01 | 2.6342E-01 | -6.1983E-02 | 6.683E-03 |
| 9 | -1 | 1.3164E-01 | -1.8651E-01 | 1.1563E-01 | -5.8206E-02 | 2.094E-02 | -4.1852E-03 | 3.3242E-04 |
| 10 | -1.3349 | -3.9047E-01 | 2.5319E-01 | -1.0116E-01 | 2.6094E-02 | -4.1728E-03 | 3.7669E-04 | -1.4734E-05 |
| 11 | -2.4765 | -1.8196E-01 | 1.0912E-01 | -5.4256E-02 | 1.763E-02 | -3.3647E-03 | 3.4089E-04 | -1.4052E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.7 | mm | 0.0936 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.78 | mm | 0.0942 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
