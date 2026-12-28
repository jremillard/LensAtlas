# Miniature camera lens, 7 elements, 4.361 mm, f/1.65

- lens: US11347030B2/table-37
- source: US11347030B2
- example: Table 37, TABLE-US-00037 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.361
- f_number: 1.65
- half_field_deg: 40.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple Inc. from the patent "Imaging lens system". It has 7 elements and
14 aspheric surfaces. The focal length is 4.361 mm at f/1.65, with a half field of 40.15 degrees.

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
- Half field: 40.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.368 | 0.454 | 1.678 / 55.3 | element 1, asphere |
| 2 | 26.231 | 0.085 | air | asphere |
| 3 | infinity | -0.035 | air | stop |
| 4 | 68.151 | 0.447 | 1.545 / 56 | element 2, asphere |
| 5 | -15.443 | 0.065 | air | asphere |
| 6 | 3.535 | 0.27 | 1.671 / 19.5 | element 3, asphere |
| 7 | 2.478 | 0.557 | air | asphere |
| 8 | -194.992 | 0.603 | 1.545 / 56 | element 4, asphere |
| 9 | -6.045 | 0.231 | air | asphere |
| 10 | -1.641 | 0.359 | 1.671 / 19.5 | element 5, asphere |
| 11 | -2.568 | 0.059 | air | asphere |
| 12 | 2.214 | 0.679 | 1.545 / 56 | element 6, asphere |
| 13 | 4.192 | 0.45 | air | asphere |
| 14 | 1.948 | 0.65 | 1.545 / 56 | element 7, asphere |
| 15 | 1.416 | 0.394 | air | asphere |
| 16 | infinity | 0.15 | 1.517 / 64.2 |  |
| 17 | infinity | 0.581 | air |  |
| 18 | infinity | -0.001758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.44743E-02 | 6.74888E-03 | -2.96218E-02 | 1.55924E-02 | -2.21316E-03 | 0 | 0 |
| 2 | 0 | -6.27155E-02 | -5.09915E-03 | 2.72039E-02 | -1.52393E-02 | 3.28068E-03 | 0 | 0 |
| 4 | 0 | -1.11696E-02 | -2.28545E-02 | 7.69463E-02 | -5.26124E-02 | 1.40864E-02 | -1.09968E-03 | 0 |
| 5 | 0 | 9.286E-03 | -9.71708E-03 | -9.62688E-03 | 5.24733E-03 | -9.1593E-04 | 2.48834E-04 | 0 |
| 6 | 0 | -7.32015E-02 | 2.60355E-02 | -1.4495E-02 | 5.26982E-03 | 1.39273E-03 | -6.60225E-04 | 0 |
| 7 | 0 | -8.04783E-02 | 4.62935E-02 | -3.49531E-02 | 2.27973E-02 | -7.83022E-03 | 1.17663E-03 | 0 |
| 8 | 0 | -3.26817E-02 | -6.23032E-03 | 2.17401E-03 | -4.85828E-03 | 1.71949E-03 | 2.96148E-04 | 0 |
| 9 | 0 | -7.74378E-02 | 6.26289E-02 | -6.82425E-02 | 4.92366E-02 | -1.83752E-02 | 2.63725E-03 | 0 |
| 10 | 0 | 4.05724E-02 | 3.09326E-04 | 3.80031E-02 | -3.48428E-02 | 1.94087E-02 | -6.10262E-03 | 7.94906E-04 |
| 11 | 0 | -3.86026E-02 | 2.0506E-02 | 2.28231E-02 | -2.75874E-02 | 1.36669E-02 | -3.27438E-03 | 3.04947E-04 |
| 12 | -1 | -6.18155E-02 | 3.38178E-02 | -1.91914E-02 | 5.51249E-03 | -8.64167E-04 | 6.82043E-05 | -2.05288E-06 |
| 13 | 0 | 1.02626E-02 | -1.73677E-03 | -4.53206E-03 | 1.73567E-03 | -2.91549E-04 | 2.41326E-05 | -7.96272E-07 |
| 14 | -1 | -1.72955E-01 | 5.19549E-02 | -1.06579E-02 | 1.52322E-03 | -1.36015E-04 | 6.61824E-06 | -1.32761E-07 |
| 15 | -1 | -1.72321E-01 | 6.08467E-02 | -1.69687E-02 | 3.18908E-03 | -3.87618E-04 | 2.95229E-05 | -1.28364E-06 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |
| 15 | 2.41956E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.361 | mm | 0.0174 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
