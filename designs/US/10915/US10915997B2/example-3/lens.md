# Miniature camera lens, 5 elements, 3.53 mm, f/2.07

- lens: US10915997B2/example-3
- source: US10915997B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.07
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging device and imaging lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.53 mm at f/2.07, with a half field of
38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.212 | air | stop in the patent, stop |
| 2 | 1.629 | 0.65 | 1.534 / 55.6 | 1 in the patent, element 1, asphere |
| 3 | -7.642 | 0.02 | air | 2 in the patent, asphere |
| 4 | 19.134 | 0.34 | 1.635 / 23.9 | 3 in the patent, element 2, asphere |
| 5 | 2.227 | 0.384 | air | 4 in the patent, asphere |
| 6 | 10.008 | 0.4 | 1.534 / 55.6 | 5 in the patent, element 3, asphere |
| 7 | -126.498 | 0.431 | air | 6 in the patent, asphere |
| 8 | -60.893 | 0.79 | 1.534 / 55.6 | 7 in the patent, element 4, asphere |
| 9 | -0.95 | 0.14 | air | 8 in the patent, asphere |
| 10 | -3.677 | 0.4 | 1.534 / 55.6 | 9 in the patent, element 5, asphere |
| 11 | 0.974 | 0.385 | air | 10 in the patent, asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.39 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 1.5849E-02 | 0 | -1.4502E-02 | 0 | 4.2777E-02 | 0 |
| 3 | 0 | 0 | 7.0374E-02 | 0 | -2.4449E-02 | 0 | -8.7094E-02 | 0 |
| 4 | 0 | -3.537E-03 | 9.0027E-03 | -1.2498E-02 | 7.8503E-02 | 3.1259E-03 | -1.5439E-01 | -5.6386E-02 |
| 5 | 0 | 3.1653E-03 | 2.8643E-02 | 1.6382E-02 | 5.0353E-02 | 1.3981E-02 | -8.3866E-02 | -3.0217E-02 |
| 6 | 0 | 1.5714E-04 | -6.4173E-02 | -6.0121E-02 | 6.3786E-02 | -6.4536E-03 | -2.9234E-02 | -1.2663E-02 |
| 7 | 8.4383 | 3.5831E-02 | -1.6296E-01 | 7.6234E-02 | -9.4044E-03 | -3.571E-02 | -3.0963E-03 | 5.0124E-03 |
| 8 | -9.5486 | -1.4109E-02 | 1.9564E-02 | -8.7918E-02 | 6.5409E-02 | 1.2689E-02 | -2.6775E-02 | -1.9387E-02 |
| 9 | -5.6552 | -5.1854E-02 | -6.4078E-02 | 8.275E-02 | 1.3239E-02 | -1.7105E-02 | -6.5723E-03 | 1.0898E-03 |
| 10 | -5.5934 | -4.1054E-02 | -5.9365E-02 | 1.0556E-02 | 1.7985E-02 | 2.1956E-04 | -3.8891E-04 | -2.9174E-04 |
| 11 | -6.359 | -9.0854E-02 | -1.0835E-02 | 2.6099E-02 | -5.5353E-03 | -5.9039E-04 | -8.5084E-04 | 4.0804E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -4.1199E-02 | 0 | -8.4563E-02 | 0 | 0 | 0 | 0 |
| 3 | -5.6022E-03 | 0 | 2.2519E-02 | 0 | 0 | 0 | 0 |
| 4 | 5.8834E-02 | 2.7122E-02 | 1.8896E-02 | 0 | 0 | 0 | 0 |
| 5 | 7.5479E-02 | 6.6378E-03 | 0 | 0 | 0 | 0 | 0 |
| 6 | 2.2628E-02 | 2.1636E-02 | 0 | 0 | 0 | 0 | 0 |
| 7 | 5.4675E-03 | 1.8718E-03 | -1.128E-03 | -1.0045E-02 | 1.3789E-02 | 1.9922E-02 | -1.4596E-02 |
| 8 | 4.1786E-03 | 5.7807E-03 | 4.6109E-04 | 0 | 0 | 0 | 0 |
| 9 | 8.5728E-04 | 9.5311E-04 | 2.8228E-05 | -2.341E-04 | 0 | 0 | 0 |
| 10 | -2.0441E-04 | -1.6231E-05 | 4.9236E-06 | 2.7451E-06 | 1.8287E-06 | 0 | 0 |
| 11 | 6.8171E-05 | -6.9678E-06 | 1.5095E-06 | -7.4312E-07 | 4.2161E-07 | 1.967E-07 | 2.3538E-07 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | -1E+01 |
| 4 | 0 | 0 | 0 | -2.8991E+00 |
| 5 | 0 | 0 | 0 | -8.5685E+00 |
| 6 | 0 | 0 | 0 | -7.2314E+00 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 |
| 11 | -1.1398E-07 | -2.0405E-08 | 4.2887E-10 | 4.2627E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. The
  aspheric terms are printed with few digits, and rounding alone can cause this.
