# Miniature camera lens, 5 elements, 2.667 mm, f/2.4

- lens: US9927595B2/embodiment-1
- source: US9927595B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.667
- f_number: 2.4
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.667 mm at f/2.4, with a half field of
40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.67161 | 0.35 | 1.544 / 56.1 | element 1, asphere |
| 2 | -4.18918 | 0.02 | air | asphere |
| 3 | infinity | 0.022 | air | stop |
| 4 | 2.99021 | 0.2 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.14049 | 0.281 | air | asphere |
| 6 | 6.14331 | 0.324 | 1.544 / 56.1 | element 3, asphere |
| 7 | -7.09446 | 0.452 | air | asphere |
| 8 | -2.93867 | 0.463 | 1.544 / 56.1 | element 4, asphere |
| 9 | -0.78418 | 0.267 | air | asphere |
| 10 | -25.32207 | 0.311 | 1.582 / 30.2 | element 5, asphere |
| 11 | 0.89747 | 0.389 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.447386 | -1.81007E-02 | -8.75315E-02 | 2.09152E-01 | -2.67436E-02 | -1.04099E+00 | 6.56942E-01 | 4.06723E-01 |
| 2 | -12.9378 | 1.15721E-01 | 4.98721E-02 | -5.78101E-01 | 3.27185E-01 | 0 | 0 | 0 |
| 4 | -73.3678 | 2.5976E-02 | 6.12836E-01 | -2.17969E+00 | 2.05772E+00 | -2.67839E-01 | 0 | 0 |
| 5 | -7.12174 | 3.5261E-02 | 5.09954E-01 | -1.28842E+00 | 5.34086E-01 | 1.52614E+00 | -2.08532E+00 | 7.23775E-01 |
| 6 | -63.8542 | -1.49299E-01 | 1.37209E-01 | -5.92824E-02 | 2.37729E-01 | 5.34039E-01 | -5.0984E-01 | -8.11985E-02 |
| 7 | 23.4986 | -1.34187E-01 | 7.55583E-03 | -1.69081E-01 | 2.02289E-01 | 3.95223E-01 | -4.82523E-01 | 5.57866E-01 |
| 8 | 0 | -4.12691E-03 | -1.07456E-02 | 6.7257E-02 | -1.46952E-01 | -4.32319E-03 | 6.85119E-02 | -1.24249E-02 |
| 9 | -3.83778 | -1.69448E-01 | 2.88583E-01 | -1.5529E-01 | 4.6243E-03 | 2.19213E-02 | -1.71177E-03 | -2.93449E-03 |
| 10 | 73.6028 | -1.28266E-01 | 3.7062E-02 | 2.07132E-03 | -1.44238E-03 | -3.1131E-05 | 5.57874E-05 | -1.9487E-05 |
| 11 | -6.80767 | -1.16831E-01 | 5.0371E-02 | -1.73617E-02 | 2.6532E-03 | -1.40744E-04 | -2.14154E-06 | 1.17604E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.667 | mm | 0.0107 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
