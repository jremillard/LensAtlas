# Miniature camera lens, 6 elements, 4.225 mm, f/2

- lens: US10816766B2/embodiment-1
- source: US10816766B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.225
- f_number: 2
- half_field_deg: 39.735
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.225 mm at f/2, with a half field of
39.735 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.735 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.871 | 0.355 | 1.7435 / 56.3 | element 1, asphere |
| 2 | 2.262 | 0.197 | air | asphere |
| 3 | 2.504 | 0.44 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.446 | 0.34 | air | asphere |
| 5 | -1932.884 | 0.259 | 1.6056 / 20.02 | element 3, asphere |
| 6 | -373.187 | 0.2 | air | asphere |
| 7 | -2.836 | 0.55 | 1.53 / 69.99 | element 4, asphere |
| 8 | -1.495 | 0.048 | air | asphere |
| 9 | -1.916 | 0.25 | 1.614 / 25.6 | element 5, asphere |
| 10 | -9.511 | 0.204 | air | asphere |
| 11 | 1.616 | 1.229 | 1.4874 / 43.05 | element 6, asphere |
| 12 | 1.852 | 0.621 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.49179 | -0.016161767 | 0.008352796 | -0.011228986 | 0.013295837 | -0.009884305 | 0.003189658 | -2.59957E-04 |
| 2 | 0.38729 | -0.031264038 | 9.1055E-04 | 0.008581547 | -0.001928465 | -0.013382933 | 0.008239422 | -0.001328269 |
| 3 | -6.4815 | -4.25687E-04 | -0.041939526 | 0.004199017 | 0.036045525 | -0.073128067 | 0.033059949 | -0.002392712 |
| 4 | 11.686 | -0.053075515 | -0.034378032 | -0.037895937 | 0.059033592 | -0.067481402 | 0.027860904 | -0.00110033 |
| 5 | -2.279E+18 | -0.083757648 | -0.039771998 | -0.063766996 | -0.008467134 | 0.027866051 | 0.003755607 | -0.002082867 |
| 6 | -7.0359E+08 | -0.050100415 | 0.038693097 | -0.14078822 | 0.15304992 | -0.087036869 | 0.020964858 | -1.11172E-04 |
| 7 | 3.1668 | -0.044641733 | 0.054301621 | 0.07676728 | -0.056355753 | -0.01200729 | 0.020621781 | -0.004431186 |
| 8 | -0.3134 | 0.008464767 | -0.035728038 | 0.061641093 | -0.036663688 | 0.018202611 | -0.002912174 | -6.41824E-05 |
| 9 | -9.9987 | 0.021710569 | -0.20382079 | 0.36118867 | -0.43053065 | 0.30206248 | -0.11165298 | 0.016685763 |
| 10 | 5.9116 | -0.16646409 | 0.23615172 | -0.25725607 | 0.17144767 | -0.063705826 | 0.0124 | -9.9E-04 |
| 11 | -11.795 | -0.16646409 | 0.031287796 | -0.002303106 | -2.7483E-04 | 1.44E-05 | 7.7E-06 | -7.14E-07 |
| 12 | -3.2878 | -0.10539554 | 0.016438127 | -0.002984639 | 3.18358E-04 | -1.76E-05 | 4.11E-07 | -3.53E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.225 | mm | 0.0169 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.16646409), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
