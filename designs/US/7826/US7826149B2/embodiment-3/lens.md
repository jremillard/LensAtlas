# Miniature camera lens, 4 elements, 3.35 mm, f/2.9

- lens: US7826149B2/embodiment-3
- source: US7826149B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 2.9
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.35 mm at f/2.9,
with a half field of 33.8 degrees.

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
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.21635 | 0.49 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.0424 | 0.005 | air | asphere |
| 3 | infinity | 0.049 | air | stop |
| 4 | -90.0837 | 0.27 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.00415 | 0.613 | air | asphere |
| 6 | -1.28956 | 0.603 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.79929 | 0.095 | air | asphere |
| 8 | -100 | 0.635 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.56482 | 0.43 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.355077 | 5.36775E-03 | -1.36818E-01 | 3.87983E-01 | -8.50583E-01 | 0 | 0 | 0 |
| 2 | 2.93499 | 1.89899E-01 | -4.07722E-01 | -5.29106E-01 | 9.56898E-01 | 0 | 0 | 0 |
| 4 | 23547.3 | 3.81627E-01 | -6.01381E-01 | 1.82084E-01 | 6.49611E-01 | 0 | 0 | 0 |
| 5 | 2.71606 | 2.54776E-01 | -1.79844E-01 | 4.98212E-01 | 0 | 0 | 0 | 0 |
| 6 | 0.257153 | -6.17848E-02 | -5.94131E-01 | 5.79064E-01 | 5.46547E-01 | 3.77591E-02 | -3.52552E+00 | 4.87822E+00 |
| 7 | -0.861389 | 8.07578E-02 | -2.06229E-01 | 3.53647E-02 | -2.223E-02 | 1.49888E-01 | 1.19465E-01 | -1.57199E-01 |
| 8 | -11525 | -1.71285E-01 | 1.0519E-01 | -1.30834E-02 | -7.81108E-03 | 5.52897E-04 | 9.38723E-04 | -2.29925E-04 |
| 9 | -9.76748 | -1.49222E-01 | 8.31522E-02 | -3.71461E-02 | 6.73686E-03 | 8.22561E-04 | -4.9354E-04 | 4.68785E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.033 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 3.368 mm and the patent prints 3.35. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
