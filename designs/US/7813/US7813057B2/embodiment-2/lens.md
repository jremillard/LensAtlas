# Miniature camera lens, 4 elements, 3.22 mm, f/2.45

- lens: US7813057B2/embodiment-2
- source: US7813057B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.45
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for taking
image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.22 mm at f/2.45, with a
half field of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.25649 | 0.545 | 1.544 / 56.1 | element 1, asphere |
| 2 | 3.9003 | 0.114 | air | asphere |
| 3 | infinity | 0.555 | air | stop |
| 4 | -1.48549 | 0.312 | 1.632 / 23.4 | element 2, asphere |
| 5 | -2.25349 | 0.268 | air | asphere |
| 6 | 1.42408 | 0.4 | 1.544 / 56.1 | element 3, asphere |
| 7 | 1.43293 | 0.258 | air | asphere |
| 8 | 1.36627 | 0.463 | 1.544 / 56.1 | element 4, asphere |
| 9 | 1.28616 | 0.124 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 0.529 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.171633 | -3.84111E-02 | 1.95153E-01 | -7.11421E-01 | 1.36482E+00 | -1.33157E+00 | 4.67451E-01 |
| 2 | 1.2817 | -5.15186E-02 | 4.59128E-01 | -1.99528E+00 | 4.39271E+00 | -5.31988E+00 | 2.73314E+00 |
| 4 | 2.72344 | -1.43445E-01 | 7.37619E-02 | 1.03776E+00 | -4.32757E+00 | 9.26894E+00 | -4.56111E+00 |
| 5 | 4.79731 | -3.56273E-01 | 4.7109E-01 | -1.59042E-01 | -2.97974E-01 | 9.82198E-01 | -3.57802E-01 |
| 6 | -0.280787 | -3.46225E-01 | 5.86214E-02 | 8.94395E-02 | -1.11329E-01 | 4.90419E-02 | -7.80245E-03 |
| 7 | -0.896741 | -2.51384E-01 | 8.55958E-02 | -4.65987E-03 | -1.49614E-02 | 5.88582E-03 | -7.58661E-04 |
| 8 | -5.08919 | -3.69495E-01 | 3.12299E-01 | -1.63477E-01 | 4.63038E-02 | -6.44879E-03 | 3.61347E-04 |
| 9 | -4.0413 | -3.06285E-01 | 2.19303E-01 | -1.0314E-01 | 2.51586E-02 | -2.92546E-03 | 1.39728E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.042 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 3.247 mm and the patent prints 3.22. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
