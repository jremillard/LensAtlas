# Miniature camera lens, 6 elements, 4.212 mm, f/2

- lens: US10554911B2/embodiment-1
- source: US10554911B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.212
- f_number: 2
- half_field_deg: 39.82
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.212 mm at f/2, with a half field of 39.82
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.303 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.845 | 0.349 | 1.7535 / 56.3 | element 1, asphere |
| 2 | 2.253 | 0.206 | air | asphere |
| 3 | 2.706 | 0.443 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.638 | 0.302 | air | asphere |
| 5 | -1033.508 | 0.253 | 1.6716 / 20.56 | element 3, asphere |
| 6 | -192.068 | 0.25 | air | asphere |
| 7 | -2.785 | 0.492 | 1.701 / 59.55 | element 4, asphere |
| 8 | -1.527 | 0.073 | air | asphere |
| 9 | -1.807 | 0.25 | 1.614 / 25.6 | element 5, asphere |
| 10 | -10.331 | 0.237 | air | asphere |
| 11 | 1.63 | 0.976 | 1.4983 / 41.31 | element 6, asphere |
| 12 | 1.909 | 0.722 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.48413 | -0.01515475 | 0.007394123 | -0.011771456 | 0.013238177 | -0.009904766 | 0.003141958 | -3.05225E-04 |
| 2 | 0.37096 | -0.023478444 | -0.001219382 | 0.006496762 | -0.001825514 | -0.011606949 | 0.007278084 | -0.001455497 |
| 3 | -7.0484 | 0.001877175 | -0.040598309 | 0.003531771 | 0.036022197 | -0.072919515 | 0.032815144 | -0.002799631 |
| 4 | 10.932 | -0.054176923 | -0.033830404 | -0.043786471 | 0.060758184 | -0.067852268 | 0.028190006 | -0.001188977 |
| 5 | -2.0925E+16 | -0.080986706 | -0.042116462 | -0.062539023 | -0.008074844 | 0.027710891 | 0.003788293 | -0.002018644 |
| 6 | -2.0366E+08 | -0.05415279 | 0.045441919 | -0.1444599 | 0.15287403 | -0.086640252 | 0.02117805 | -2.034E-04 |
| 7 | 3.0549 | -0.049447556 | 0.052898474 | 0.075535078 | -0.055646583 | -0.011697609 | 0.020743212 | -0.004512136 |
| 8 | -0.36993 | 0.015579085 | -0.038108159 | 0.060094843 | -0.034659578 | 0.015927939 | -0.002368972 | 8.92185E-07 |
| 9 | -8.9858 | 0.01983943 | -0.19989219 | 0.36929236 | -0.43814227 | 0.30366291 | -0.11056702 | 0.016242628 |
| 10 | -25.522 | -0.17470182 | 0.24860904 | -0.26065052 | 0.17144011 | -0.063676299 | 0.0123 | -9.77E-04 |
| 11 | -11.315 | -0.17470182 | 0.031010766 | -0.002221729 | -2.76466E-04 | 1.4E-05 | 7.63E-06 | -7.06E-07 |
| 12 | -4.4648 | -0.10569442 | 0.016450877 | -0.002995056 | 3.19567E-04 | -1.72E-05 | 3.94E-07 | -7.11E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.212 | mm | 0.0168 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.17470182), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
