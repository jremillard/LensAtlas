# Miniature camera lens, 5 elements, 4.12 mm, f/2.46

- lens: US8786962B2/embodiment-9
- source: US8786962B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 2.46
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.12 mm at f/2.46, with a half field of
34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.4278 | 0.528 | 1.544 / 55.9 | element 1, asphere |
| 3 | 10.4465 | 0.122 | air | asphere |
| 4 | 6.3651 | 0.245 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.12015 | 0.331 | air | asphere |
| 6 | 16.7342 | 0.281 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.4758 | 0.463 | air | asphere |
| 8 | -0.80711 | 0.296 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.00839 | 0.126 | air | asphere |
| 10 | 2.28036 | 0.895 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.9749 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.614 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0733966 | 7.99575E-04 | 3.73615E-02 | -1.29928E-01 | 2.01181E-01 | -1.22336E-01 | -4.05439E-02 | 0 |
| 3 | 14.3813 | -1.12178E-01 | 2.03321E-01 | -2.24148E-01 | 2.21329E-02 | -1.43616E-02 | -7.39386E-04 | 0 |
| 4 | -41.6987 | -2.38832E-01 | 5.2163E-01 | -5.11807E-01 | 1.3095E-01 | -3.6489E-02 | 9.82225E-02 | 0 |
| 5 | -4.95665 | -1.35025E-01 | 4.33015E-01 | -3.66398E-01 | 1.53048E-01 | -7.20635E-02 | 1.36283E-01 | 0 |
| 6 | -75.6432 | -1.34166E-01 | -1.10641E-01 | 2.05193E-01 | -4.433E-02 | -2.38203E-01 | 3.99472E-01 | -1.85724E-01 |
| 7 | -100 | -1.03734E-01 | -6.55337E-02 | 8.44413E-02 | 4.08417E-02 | 1.6178E-02 | -2.66998E-02 | 9.04406E-04 |
| 8 | -3.11431 | 4.12233E-02 | -3.35428E-01 | 4.73909E-01 | -1.68392E-01 | -3.92614E-03 | -5.6161E-03 | 0 |
| 9 | -0.673728 | 1.813E-01 | -1.35208E-01 | 6.91017E-02 | 6.31446E-02 | -1.63899E-02 | -2.68851E-02 | 9.46199E-03 |
| 10 | -23.2157 | -1.49956E-01 | 4.88948E-02 | -1.21224E-02 | 2.1463E-03 | 5.28368E-04 | -2.36927E-04 | 1.68848E-05 |
| 11 | -11.9967 | -7.79433E-02 | 2.31545E-02 | -7.76169E-03 | 1.68707E-03 | -2.14977E-04 | 1.0303E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.08 | mm | 0.0406 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.62 | mm | 0.061 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.83 | mm | 0.119 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 833.28 | mm | 6.67 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
