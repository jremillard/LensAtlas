# Miniature camera lens, 6 elements, 2.79 mm, f/2.19

- lens: US8908290B1/embodiment-6
- source: US8908290B1
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.19
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.79 mm at f/2.19, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.073 | air | stop |
| 2 | 2.026 | 0.278 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.147 | 0.1 | air | asphere |
| 4 | 1.419 | 0.275 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.921 | 0.182 | air | asphere |
| 6 | 5.451 | 0.56 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.482 | 0.313 | air | asphere |
| 8 | -0.516 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.138 | 0.05 | air | asphere |
| 10 | 1.527 | 0.608 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.683 | 0.05 | air | asphere |
| 12 | 1.056 | 0.352 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.748 | 0.6 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.2885 | -7.7139E-02 | 1.088E-01 | -4.356E-01 | 1.0898E-02 | 7.426E-01 | -1.0028E+00 |
| 3 | -0.82166 | -3.5815E-01 | 4.5328E-01 | -2.1343E+00 | 4.6724E+00 | -7.1562E+00 | 4.7918E+00 |
| 4 | -4.1491 | -1.591E-01 | 3.6786E-01 | -1.9921E+00 | 4.6092E+00 | -7.2859E+00 | 4.6681E+00 |
| 5 | -4.6094 | -5.5275E-02 | -1.1531E-02 | -8.1457E-02 | -4.8998E-01 | 9.6919E-01 | -6.3861E-01 |
| 6 | -2.1551 | -1.6211E-01 | 5.0082E-02 | -2.4948E-01 | -4.2011E-01 | 1.1424E+00 | -6.0084E-01 |
| 7 | 4.1469 | -3.7936E-02 | -4.3853E-01 | 1.0189E+00 | -1.3052E+00 | 4.9712E-01 | 1.4849E-01 |
| 8 | -1.2622 | 9.89E-01 | -4.2342E+00 | 1.0393E+01 | -1.3901E+01 | 9.5379E+00 | -2.6377E+00 |
| 9 | -1.3363 | 2.1063E-01 | -9.2367E-01 | 1.7968E+00 | -1.6058E+00 | 6.9365E-01 | -1.1787E-01 |
| 10 | -14.102 | 4.5205E-02 | -3.8104E-02 | 1.2458E-02 | -6.8848E-03 | 2.4338E-03 | -3.8501E-04 |
| 11 | -5.738 | 2.1327E-01 | -1.4776E-01 | 4.7264E-02 | -4.8046E-03 | -8.5504E-04 | 1.6581E-04 |
| 12 | -3.8479 | -1.6121E-01 | -1.6901E-02 | 4.6369E-02 | -1.612E-02 | 2.3342E-03 | -1.2658E-04 |
| 13 | -2.9169 | -1.5899E-01 | 5.3118E-02 | -7.2418E-03 | -4.4395E-04 | 2.1877E-04 | -1.61E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A10 of surface 2 as -1.0898E-02. With 0.010898 the image of a point is 0.9 um
  wide per mm of focal length in place of 3, so the printed number is a misprint. The table has the
  corrected number.
