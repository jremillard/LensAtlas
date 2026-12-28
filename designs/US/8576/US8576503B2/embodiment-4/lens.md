# Miniature camera lens, 4 elements, 3.47 mm, f/2.8

- lens: US8576503B2/embodiment-4
- source: US8576503B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.8
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.47 mm at f/2.8, with a
half field of 32.4 degrees.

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
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.04908 | 0.482 | 1.544 / 55.9 | element 1, asphere |
| 3 | 30.8356 | 0.07 | air | asphere |
| 4 | -29.0539 | 0.26 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.0218 | 0.529 | air | asphere |
| 6 | -2.32845 | 0.729 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.7105 | 0.137 | air | asphere |
| 8 | 1.38957 | 0.493 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.15007 | 0.45 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.612604 | 5.21816E-02 | 7.59986E-02 | -6.94473E-01 | 1.96333E+00 | -2.37642E+00 | -1.98236E+00 | 0 |
| 3 | -1 | -1.25487E-01 | -9.63337E-02 | -5.77796E-01 | 2.03706E+00 | -4.59311E+00 | 3.01863E-05 | 0 |
| 4 | -1 | -1.77062E-02 | 6.82382E-02 | -2.00816E-01 | 3.57463E-01 | 1.11557E+00 | -5.32128E+00 | 0 |
| 5 | 10.1208 | 1.54736E-01 | 2.38064E-01 | 1.36516E-01 | 5.94549E-01 | 8.80708E-01 | 3.01598E-05 | 0 |
| 6 | -9.96092 | -2.15987E-01 | -1.11782E-01 | -9.12295E-01 | 3.02964E+00 | -3.23305E+00 | -1.64877E+00 | 3.86723E+00 |
| 7 | 8.56904 | -5.89115E-01 | 8.1565E-01 | -8.21883E-01 | 3.95292E-01 | 1.33161E-01 | -1.78524E-01 | 3.98864E-02 |
| 8 | -9.15983 | -6.06262E-01 | 3.16725E-01 | -4.18996E-02 | -5.35131E-03 | -2.89722E-04 | 1.01988E-03 | -2.50793E-04 |
| 9 | -5.51164 | -2.59364E-01 | 1.37765E-01 | -5.58302E-02 | 1.12579E-02 | 3.18566E-05 | -5.85614E-04 | 9.42212E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.98 | mm | 0.0158 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.32 | mm | 0.0346 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.48 | mm | 0.0758 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -44.65 | mm | 0.357 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
