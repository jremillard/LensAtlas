# Miniature camera lens, 5 elements, 3.4 mm, f/1.86

- lens: US10185128B2/embodiment-5
- source: US10185128B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 1.86
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.4 mm at f/1.86, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.202 | air | stop |
| 2 | 1.602 | 0.598 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.753 | 0.013 | air | asphere |
| 4 | infinity | 0.016 | air |  |
| 5 | 6.393 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 6 | 3.767 | 0.364 | air | asphere |
| 7 | 3.878 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 8 | 2.845 | 0.22 | air | asphere |
| 9 | -5.101 | 1.028 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.839 | 0.104 | air | asphere |
| 11 | -100 | 0.562 | 1.535 / 55.8 | element 5, asphere |
| 12 | 0.941 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.5226 | 1.8007E-01 | -1.6642E-01 | 9.1198E-02 | -8.6744E-03 | -7.5908E-02 | 0 | 0 |
| 3 | 8.3642 | -5.7225E-01 | 2.1145E+00 | -3.9147E+00 | 3.1965E+00 | -9.9974E-01 | 0 | 0 |
| 5 | 15.385 | -5.3445E-01 | 2.2723E+00 | -3.8667E+00 | 2.9783E+00 | -8.2763E-01 | 0 | 0 |
| 6 | -99 | 7.5084E-02 | 1.288E-01 | 1.7873E-01 | -6.0909E-01 | 4.0118E-01 | 0 | 0 |
| 7 | -99 | -2.1363E-01 | -2.2063E-01 | 4.3365E-01 | -5.5496E-01 | 2.9259E-01 | 0 | 0 |
| 8 | -6.1187 | -2.7587E-01 | 1.4074E-01 | -1.3347E-01 | 7.8026E-02 | 3.1886E-03 | 0 | 0 |
| 9 | -14.666 | -3.1348E-02 | 3.0044E-02 | -1.5692E-01 | 1.8549E-01 | -6.0982E-02 | 0 | 0 |
| 10 | -0.87893 | 3.7357E-01 | -5.8481E-01 | 7.4865E-01 | -6.6382E-01 | 3.6918E-01 | -1.0816E-01 | 1.2521E-02 |
| 11 | -99 | -9.8532E-02 | -1.1329E-04 | 1.5566E-02 | -2.7144E-03 | -4.1174E-04 | 1.4728E-04 | -1.053E-05 |
| 12 | -6.0791 | -7.5817E-02 | 2.8374E-02 | -8.7444E-03 | 1.6822E-03 | -1.6667E-04 | 4.4156E-06 | 2.9667E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.59 | mm | 0.0287 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.4 | mm | 0.115 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.92 | mm | 0.143 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.74 | mm | 0.0139 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
