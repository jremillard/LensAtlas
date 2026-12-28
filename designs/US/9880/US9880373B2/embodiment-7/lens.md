# Miniature camera lens, 5 elements, 5.51 mm, f/2.8

- lens: US9880373B2/embodiment-7
- source: US9880373B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.51
- f_number: 2.8
- half_field_deg: 27.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.51 mm at f/2.8, with a half field of 27.6 degrees.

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
- Half field: 27.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.331 | air | stop |
| 2 | 1.589 | 1.058 | 1.53 / 55.8 | element 1, asphere |
| 3 | -16.975 | 0.159 | air | asphere |
| 4 | -4.094 | 0.3 | 1.65 / 21.5 | element 2, asphere |
| 5 | 124.255 | 0.14 | air | asphere |
| 6 | -6.082 | 0.32 | 1.65 / 21.5 | element 3, asphere |
| 7 | -6.028 | 0.464 | air | asphere |
| 8 | -7.503 | 1.358 | 1.544 / 56 | element 4, asphere |
| 9 | 5.007 | 0.126 | air | asphere |
| 10 | 4.99 | 0.844 | 1.639 / 23.5 | element 5, asphere |
| 11 | 4.905 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.593 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5768 | 4.6815E-02 | 1.0628E-02 | -1.4105E-02 | 1.6501E-02 | -7.5722E-03 | 0 | 0 |
| 3 | -90 | 4.9211E-02 | -4.9534E-02 | -7.2989E-02 | 6.7737E-02 | 4.5001E-03 | 0 | 0 |
| 4 | -31.153 | 7.6639E-02 | -2.9895E-01 | 3.971E-01 | -6.2028E-01 | 6.7615E-01 | -2.6225E-01 | 0 |
| 5 | 10 | 4.4098E-02 | -4.4876E-01 | 1.59E-01 | 4.3976E-01 | -5.2115E-01 | 1.8081E-01 | 0 |
| 6 | -0.005949 | -7.896E-02 | 4.5626E-02 | -1.222E+00 | 3.4445E+00 | -3.7655E+00 | 1.4062E+00 | 3.6434E-02 |
| 7 | -2.295 | 1.7914E-02 | 1.2165E-01 | -4.9961E-01 | 1.6483E+00 | -2.0566E+00 | 1.0427E+00 | -1.6147E-01 |
| 8 | -2.5657 | -3.1312E-02 | 4.9432E-03 | -6.7826E-02 | 1.45E-01 | -1.1838E-01 | 4.2405E-02 | -5.5378E-03 |
| 9 | -49.332 | 1.6265E-02 | -4.4706E-02 | 2.8393E-02 | -9.5933E-03 | 1.7988E-03 | -1.8742E-04 | 8.7185E-06 |
| 10 | -1.3963 | -5.8969E-02 | -1.3382E-02 | 2.1793E-02 | -8.8066E-03 | 1.7182E-03 | -1.6231E-04 | 5.8545E-06 |
| 11 | -0.000000022224 | -5.5262E-02 | 3.1679E-04 | 5.6125E-03 | -1.9959E-03 | 3.1598E-04 | -2.2685E-05 | 5.668E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.51 | mm | 0.022 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.09 | mm | 0.0487 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 314 | mm | 2.51 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 157.21 | mm | 1.26 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
