# Miniature camera lens, 6 elements, 4.26 mm, f/2.2

- lens: US10203482B2/example-4
- source: US10203482B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.26 mm at f/2.2, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.264 | air | stop |
| 2 | 1.692 | 0.61 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 9.965 | 0.066 | air | asphere |
| 4 | 9.192 | 0.24 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 3.58 | 0.295 | air | asphere |
| 6 | 6.486 | 0.458 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 11.687 | 0.322 | air | asphere |
| 8 | -10.403 | 0.346 | 1.6391 / 23.25 | element 4, asphere |
| 9 | 100 | 0.209 | air | asphere |
| 10 | 10.132 | 0.609 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.176 | 0.02 | air | asphere |
| 12 | -12.263 | 0.586 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 0.997 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.751 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.14E-02 | 2.003E-02 | -8.841E-02 | 1.001E-01 | -5.931E-02 | 0 | 0 |
| 3 | 0 | -2.355E-01 | 4.4E-01 | -4.256E-01 | 1.269E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.247E-01 | 7.636E-01 | -7.201E-01 | 2.722E-01 | -1.222E-02 | 0 | 0 |
| 5 | 0 | -2.093E-01 | 5.165E-01 | -5.112E-01 | 2.929E-01 | -6.154E-02 | 0 | 0 |
| 6 | 0 | -1.957E-01 | 1.28E-01 | -1.771E-01 | 2.03E-01 | -5.938E-02 | 0 | 0 |
| 7 | 0 | -1.018E-01 | -5.208E-02 | 7.071E-02 | -3.804E-02 | 2.315E-02 | 0 | 0 |
| 8 | 0 | -6.768E-02 | 1.315E-02 | -2.011E-02 | -1.865E-03 | 2.094E-02 | -9.781E-03 | 0 |
| 9 | 0 | -1.478E-01 | 1.509E-01 | -1.931E-01 | 1.782E-01 | -9.064E-02 | 2.344E-02 | -2.462E-03 |
| 10 | 0 | -2.75E-03 | -1.134E-02 | -7.92E-03 | 1.722E-03 | 0 | 0 | 0 |
| 11 | -7.797 | 5.95E-02 | -7.888E-04 | -1.052E-02 | -2.255E-03 | 3.285E-03 | -8.406E-04 | 6.77E-05 |
| 12 | 0 | -9.737E-02 | 2.05E-02 | 1.037E-02 | -5.002E-03 | 7.7E-04 | -4.159E-05 | 0 |
| 13 | -7.557 | -8.533E-02 | 4.115E-02 | -1.547E-02 | 3.789E-03 | -5.726E-04 | 4.742E-05 | -1.621E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
