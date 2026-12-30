# Miniature camera lens, 6 elements, 3.15 mm, f/2.6

- lens: US8472128B2/embodiment-1
- source: US8472128B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.15
- f_number: 2.6
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.15 mm at f/2.6, with a
half field of 34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.042 | air | stop |
| 2 | 3.7068 | 0.593 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.85342 | 0.171 | air | asphere |
| 4 | -5.3581 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.1005 | 0.243 | air | asphere |
| 6 | 3.147 | 0.394 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.8539 | 0.11 | air | asphere |
| 8 | -6.2292 | 0.286 | 1.544 / 55.9 | element 4, asphere |
| 9 | -10.117 | 0.115 | air | asphere |
| 10 | 11.5015 | 0.725 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.66445 | 0.086 | air | asphere |
| 12 | -25 | 0.341 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.58855 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -57.2351 | 3.84351E-02 | -3.59424E-01 | 3.36789E-01 | -5.18074E-01 | -1.67515E-02 | -9.01783E-03 |
| 3 | -2.9393 | -1.09407E-01 | -1.69034E-01 | 1.79247E-02 | 1.14204E-01 | -1.97931E-01 | -4.21505E-03 |
| 4 | 0.60545 | -3.43399E-02 | -1.72809E-01 | 3.92237E-01 | -6.89319E-01 | 9.27853E-01 | -4.71235E-01 |
| 5 | -23.5567 | -2.90346E-02 | -4.319E-02 | 1.54637E-01 | -3.5599E-01 | 3.85117E-01 | -1.38476E-01 |
| 6 | -18.6976 | -1.38124E-01 | -4.54925E-02 | 2.49431E-01 | -3.14677E-01 | 1.33156E-01 | 0 |
| 7 | -0.368752 | -1.16066E-01 | -8.85093E-02 | 1.103E-01 | -9.6533E-02 | 2.99398E-02 | 0 |
| 8 | 24.4726 | 8.35723E-02 | 4.92063E-02 | -2.30157E-01 | 3.00894E-01 | -1.70101E-01 | 3.8656E-02 |
| 9 | 19.9921 | -1.29264E-02 | 8.89125E-03 | 1.29232E-02 | 4.85775E-03 | -8.71959E-04 | 0 |
| 10 | -20 | -2.736E-02 | 8.9868E-03 | -7.8987E-03 | -7.90963E-04 | 2.04908E-03 | 0 |
| 11 | -4.62452 | -7.27893E-02 | 1.4042E-01 | -1.22672E-01 | 6.63931E-02 | -1.6966E-02 | 2.0257E-03 |
| 12 | -1 | -7.91567E-02 | -4.19947E-02 | 3.03688E-02 | -6.62147E-03 | -1.2805E-03 | 1.03221E-03 |
| 13 | -5.27621 | -9.70641E-02 | 3.84345E-02 | -1.31556E-02 | 2.53253E-03 | -2.38698E-04 | 4.57673E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.15 | mm | 0.0126 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0014 mm, and at least 0.0530 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
