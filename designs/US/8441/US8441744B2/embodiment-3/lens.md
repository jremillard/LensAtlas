# Miniature camera lens, 4 elements, 3.88 mm, f/2.95

- lens: US8441744B2/embodiment-3
- source: US8441744B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.95
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
4 elements and 8 aspheric surfaces. The focal length is 3.88 mm at f/2.95, with a half field of 35.8
degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.79993 | 0.404 | 1.544 / 55.9 | element 1, asphere |
| 2 | -12.3509 | -0.044 | air | asphere |
| 3 | infinity | 0.074 | air | stop |
| 4 | -39.2619 | 0.311 | 1.544 / 55.9 | element 2, asphere |
| 5 | -5.8585 | 0.358 | air | asphere |
| 6 | -1.12141 | 0.676 | 1.634 / 23.8 | element 3, asphere |
| 7 | -2.14456 | 0.591 | air | asphere |
| 8 | 1.91311 | 0.861 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.59664 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.91005 | -3.43741E-02 | -1.30667E-01 | -6.89615E-02 | -6.40978E-01 | 2.02121E-01 | 1.84931E-01 | 8.55827E-01 |
| 2 | 1 | -3.11504E-01 | -2.33894E-02 | 5.21859E-01 | -5.42902E-01 | -2.9542E-01 | 1.04819E+00 | 1.98897E-01 |
| 4 | -1 | -2.68188E-01 | 2.13812E-01 | 4.88961E-01 | 3.58591E-02 | -1.50981E-01 | -2.36859E-01 | 6.09777E-01 |
| 5 | -1 | -1.81235E-01 | 5.0272E-03 | 2.78699E-01 | -7.04995E-01 | 4.41155E-01 | 4.089E-01 | -2.11018E-01 |
| 6 | -4.74852 | -5.68116E-01 | 6.49653E-01 | -3.58433E-01 | 1.80189E-01 | -4.34835E-01 | 3.35124E-01 | -3.37392E-01 |
| 7 | -0.243793 | -1.31533E-01 | 2.73922E-01 | -1.11314E-01 | 8.23009E-02 | -1.39056E-02 | -3.21256E-02 | 1.26596E-02 |
| 8 | -9.84519 | -1.43841E-01 | 5.47163E-02 | -9.65635E-03 | 5.0869E-04 | -5.13168E-05 | -1.26764E-04 | 4.11675E-05 |
| 9 | -5.99125 | -8.26774E-02 | 2.46484E-02 | -5.60482E-03 | 6.05392E-04 | -9.72147E-06 | -4.51335E-06 | -1.0122E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.61 | mm | 0.101 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -316.16 | mm | 2.53 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
