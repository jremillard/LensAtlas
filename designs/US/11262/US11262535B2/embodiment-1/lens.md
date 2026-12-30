# Miniature camera lens, 6 elements, 3.648 mm, f/1.79

- lens: US11262535B2/embodiment-1
- source: US11262535B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.648
- f_number: 1.79
- half_field_deg: 40.035
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.648 mm at f/1.79, with a half field
of 40.035 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.217 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.035 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.004 | 0.551 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 2.453 | 0.26 | air | asphere |
| 3 | 6.412 | 0.25 | 1.67 / 19.39 | element 2, asphere |
| 4 | 2.431 | 0.035 | air | asphere |
| 5 | 2.517 | 0.764 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -6.853 | 0.093 | air | asphere |
| 7 | 1.818 | 0.36 | 1.615 / 25.92 | element 4, asphere |
| 8 | 2.363 | 0.714 | air | asphere |
| 9 | 5.786 | 0.78 | 1.5444 / 55.82 | element 5, asphere |
| 10 | 8.968 | 0.479 | air | asphere |
| 11 | 2.417 | 0.266 | 1.5346 / 55.69 | element 6, asphere |
| 12 | 1.254 | 0.463 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.47969 | -9.4796E-04 | 0.0018183 | 0.0034252 | -0.02887 | 0.063063 | -0.071525 | 0.046192 | -0.015544 | 0.0020592 |
| 2 | 2.8442 | -0.036487 | -0.044289 | 0.29513 | -1.3071 | 3.0682 | -4.2134 | 3.3546 | -1.4292 | 0.25126 |
| 3 | 6.2263 | -0.13122 | 0.15058 | -0.37084 | 0.49444 | -0.30408 | -0.056626 | 0.18653 | -0.090308 | 0.013993 |
| 4 | 0.37411 | -0.27599 | 0.63109 | -1.6213 | 3.1311 | -4.4435 | 4.4531 | -2.9391 | 1.1297 | -0.18926 |
| 5 | 2.8644 | -0.24374 | 0.5683 | -1.4883 | 2.8666 | -4.0491 | 3.9571 | -2.4978 | 0.90383 | -0.14115 |
| 6 | 24.468 | -0.31312 | 0.51753 | -0.58008 | 0.24065 | 0.33886 | -0.65065 | 0.49307 | -0.18746 | 0.029401 |
| 7 | -0.34644 | -0.2316 | 0.341 | -0.38078 | 0.31159 | -0.18797 | 0.080598 | -0.023112 | 0.0039794 | -3.1184E-04 |
| 8 | 0.43801 | 0.030547 | -0.15483 | 0.30287 | -0.34387 | 0.24538 | -0.11227 | 0.031751 | -0.0049878 | 3.2589E-04 |
| 9 | -19.916 | 0.025607 | -0.067089 | 0.049938 | -0.035174 | 0.018077 | -0.0060591 | 0.0011666 | -1.1509E-04 | 4.4965E-06 |
| 10 | 9.3925 | 0.088816 | -0.090636 | 0.052168 | -0.021395 | 0.0060939 | -0.0011518 | 1.356E-04 | -8.901E-06 | 2.4535E-07 |
| 11 | -0.73451 | -0.17055 | 0.028843 | 0.015408 | -0.0098237 | 0.0025917 | -3.8935E-04 | 3.4402E-05 | -1.6636E-06 | 3.3958E-08 |
| 12 | -0.88425 | -0.23357 | 0.091825 | -0.027897 | 0.00609 | -9.3996E-04 | 9.7879E-05 | -6.3637E-06 | 2.281E-07 | -3.3991E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.648 | mm | 0.0146 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent. The text prints 4
  9444E-01, read as 4.9444E-01.
