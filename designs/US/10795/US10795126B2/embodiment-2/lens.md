# Miniature camera lens, 6 elements, 4.08 mm, f/2

- lens: US10795126B2/embodiment-2
- source: US10795126B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 2
- half_field_deg: 40.72
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.08 mm at f/2, with a half field of
40.72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.264 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.806 | 0.355 | 1.5632 / 56.3 | element 1, asphere |
| 2 | 1.923 | 0.098 | air | asphere |
| 3 | 2.141 | 0.544 | 1.514 / 56.8 | element 2, asphere |
| 4 | 8.339 | 0.308 | air | asphere |
| 5 | 8.219 | 0.225 | 1.6131 / 20.87 | element 3, asphere |
| 6 | 8.204 | 0.269 | air | asphere |
| 7 | -3.061 | 0.506 | 1.6808 / 59.09 | element 4, asphere |
| 8 | -1.653 | 0.071 | air | asphere |
| 9 | -1.556 | 0.364 | 2.0949 / 25.6 | element 5, asphere |
| 10 | -3.445 | 0.243 | air | asphere |
| 11 | 1.348 | 0.692 | 2.1007 / 38.4 | element 6, asphere |
| 12 | 1.295869 | 0.809 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.17564 | -1.5020124E-02 | -1.050961E-03 | -1.4416813E-02 | 1.4254611E-02 | -9.185454E-03 | 2.820872E-03 | -1.754603E-03 |
| 2 | -0.51643 | -3.6789335E-02 | -2.120834E-03 | 2.10861E-04 | -4.94603E-03 | -1.0629584E-02 | 5.663991E-03 | -3.333911E-03 |
| 3 | -6.0117 | 3.4526911E-02 | -4.0866897E-02 | 2.038626E-03 | 3.6838851E-02 | -6.5316356E-02 | 2.9535997E-02 | -6.76134E-03 |
| 4 | 34.63 | -4.4530989E-02 | -2.8820022E-02 | -2.9681248E-02 | 5.4072892E-02 | -6.1820498E-02 | 2.4146665E-02 | -1.713697E-03 |
| 5 | -28.088 | -8.5044444E-02 | -4.2518323E-02 | -5.4542704E-02 | -5.353482E-03 | 2.6540803E-02 | 3.642263E-03 | -2.208372E-03 |
| 6 | -15.276 | -5.6347231E-02 | 4.1473329E-02 | -1.4083409E-01 | 1.5075712E-01 | -8.7561209E-02 | 2.0703839E-02 | 6.59327E-04 |
| 7 | 4.085 | -2.8261371E-02 | 4.000153E-02 | 6.8906139E-02 | -5.6470089E-02 | -1.1519018E-02 | 2.1720251E-02 | -4.461413E-03 |
| 8 | -0.30589 | 1.2699457E-02 | -3.6894483E-02 | 5.3990226E-02 | -3.7505527E-02 | 1.6258627E-02 | -2.344397E-03 | 3.62882E-04 |
| 9 | -6.9322 | 8.971686E-03 | -1.8593235E-01 | 3.6558026E-01 | -4.3559152E-01 | 3.031406E-01 | -1.10669E-01 | 1.6047923E-02 |
| 10 | -2.127 | -1.5330517E-01 | 2.4374957E-01 | -2.5756315E-01 | 1.7090398E-01 | -6.3925978E-02 | 1.23E-02 | -9.61E-04 |
| 11 | -7.3577 | -1.5330517E-01 | 2.9966727E-02 | -2.063102E-03 | -2.59275E-04 | 1.42E-05 | 7.18E-06 | -6.98E-07 |
| 12 | -7.4083 | -1.1333795E-01 | 1.7254151E-02 | -2.916133E-03 | 3.05115E-04 | -1.7E-05 | 4.2E-07 | -1.07E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15330517), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
