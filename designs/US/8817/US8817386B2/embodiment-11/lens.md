# Miniature camera lens, 4 elements, 4.47 mm, f/2.5

- lens: US8817386B2/embodiment-11
- source: US8817386B2
- example: Embodiment 11, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.47
- f_number: 2.5
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 4.47 mm at f/2.5, with a half field
of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.267 | air | stop |
| 2 | 1.48448 | 0.948 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.02 | 0.04 | air | asphere |
| 4 | -20.8166 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.68751 | 0.242 | air | asphere |
| 6 | infinity | 0.338 | air |  |
| 7 | -2.71458 | 0.497 | 1.64 / 23.3 | element 3, asphere |
| 8 | -3.1393 | 0.572 | air | asphere |
| 9 | 1.67514 | 0.532 | 1.544 / 55.9 | element 4, asphere |
| 10 | 1.39017 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.516 / 64.1 |  |
| 12 | infinity | 0.673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.811937 | 1.56425E-02 | 6.47889E-02 | -2.41681E-01 | 6.07479E-01 | -9.47937E-01 | 7.79368E-01 | -2.64478E-01 |
| 3 | 17.1037 | 1.58107E-02 | -2.3881E-02 | -7.92954E-02 | 2.90103E-01 | -9.43262E-01 | 1.14564E+00 | -4.57426E-01 |
| 4 | 95.28 | 3.97654E-02 | 4.8122E-03 | -7.77967E-02 | 4.45609E-01 | -1.54609E+00 | 1.92714E+00 | -7.84276E-01 |
| 5 | -22.005 | 1.87173E-01 | -5.39089E-02 | -1.0629E-01 | 8.39435E-01 | -1.63419E+00 | 1.37236E+00 | -3.30834E-01 |
| 7 | 6.00641 | -1.74767E-01 | 3.57886E-01 | -1.15608E+00 | 2.22283E+00 | -2.34596E+00 | 1.4215E+00 | -4.06369E-01 |
| 8 | -34.0456 | -3.73038E-01 | 3.91514E-01 | -3.58871E-01 | 1.54522E-01 | 4.53333E-02 | -5.04446E-02 | 8.56125E-03 |
| 9 | -6.60094 | -2.46727E-01 | 7.35557E-02 | -7.12087E-03 | 2.05192E-04 | -4.3708E-06 | -1.89178E-05 | 3.62066E-06 |
| 10 | -4.52613 | -1.75824E-01 | 7.3217E-02 | -2.38863E-02 | 4.21842E-03 | -9.44743E-05 | -9.76173E-05 | 1.18045E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.0179 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
