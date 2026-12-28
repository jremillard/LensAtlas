# Miniature camera lens, 6 elements, 3.47 mm, f/2.1

- lens: US9366841B2/example-6
- source: US9366841B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.1
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.47 mm at f/2.1, with a half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.922 | 0.589 | 1.535 / 56.1 | element 1, asphere |
| 3 | -13.833 | 0.042 | air | asphere |
| 4 | 2.396 | 0.318 | 1.6355 / 24 | element 2, asphere |
| 5 | 1.331 | 0.282 | air | asphere |
| 6 | 3.827 | 0.464 | 1.535 / 56.1 | element 3, asphere |
| 7 | -14.19 | 0.287 | air | asphere |
| 8 | -1.133 | 0.337 | 1.6355 / 24 | element 4, asphere |
| 9 | -1.899 | 0.027 | air | asphere |
| 10 | 1.932 | 0.538 | 1.535 / 56.1 | element 5, asphere |
| 11 | -1.746 | 0.14 | air | asphere |
| 12 | -2.109 | 0.43 | 1.535 / 56.1 | element 6, asphere |
| 13 | 1.765 | 0.17 | air | asphere |
| 14 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.685 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.372E-04 | 3.222E-02 | -3.71E-01 | 9.753E-01 | -1.152E+00 | 4.579E-01 | 0 |
| 3 | 0 | -8.737E-02 | 2.495E-01 | -5.841E-01 | 6.647E-01 | -5.936E-01 | 2.383E-01 | 0 |
| 4 | -35.91 | -3.104E-02 | 4.152E-02 | 5.876E-02 | -4.794E-01 | 3.343E-01 | 0 | 0 |
| 5 | -5.121 | -5.003E-02 | 8.329E-02 | -1.184E-02 | -2.476E-01 | 1.674E-01 | 0 | 0 |
| 6 | 0 | -1.298E-01 | -6.014E-02 | -4.986E-02 | 1.15E-01 | 2.359E-02 | 0 | 0 |
| 7 | 0 | -8.535E-02 | 9.285E-03 | -3.3E-01 | 2.329E-01 | 7.564E-02 | 0 | 0 |
| 8 | 0 | 4.836E-01 | -3.244E-01 | 4.336E-02 | 1.295E-01 | 1.734E-02 | -2.172E-02 | 0 |
| 9 | -0.1991 | -3.706E-02 | 1.419E-01 | -2.192E-02 | -2.743E-02 | 1.052E-02 | 0 | 0 |
| 10 | -9.688 | -1.096E-01 | 5.499E-02 | -5.287E-02 | 5.087E-03 | 3.761E-03 | -4.067E-05 | 0 |
| 11 | -15.92 | 1.307E-01 | -6.968E-02 | 2.086E-03 | 3.349E-03 | 5.275E-04 | -2.942E-04 | 0 |
| 12 | -9.191 | 6.745E-03 | 9.064E-03 | -1.192E-03 | -5.723E-04 | 1.291E-05 | 5.359E-05 | -7.482E-06 |
| 13 | -14.88 | -5.052E-02 | 1.03E-02 | -3.739E-03 | 9.132E-05 | 1.21E-04 | 6.264E-06 | -3.257E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.68 | mm | 0.0454 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.73 | mm | 0.0138 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
