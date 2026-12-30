# Miniature camera lens, 4 elements, 4.24 mm, f/2.8

- lens: US8531780B2/embodiment-3
- source: US8531780B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 6 aspheric surfaces. The focal length is 4.24 mm at f/2.8, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.30817 | 1.437 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.13877 | 4.3 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 2.2728 | 1.257 | 1.517 / 64.2 | element 2 |
| 5 | -4.9363 | 0.511 | air |  |
| 6 | 12.225 | 0.3 | 1.632 / 23.4 | element 3, asphere |
| 7 | 2.48465 | 0.55 | air | asphere |
| 8 | 21.7659 | 0.676 | 1.53 / 55.8 | element 4, asphere |
| 9 | -4.3267 | 2 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.806 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.94528 | 2.12366E-02 | -2.75958E-03 | 1.88082E-04 | -5.7692E-06 | 1.83495E-08 | 0 | 0 |
| 2 | -1.04185 | 2.9818E-02 | 1.83102E-03 | -2.25581E-03 | 9.3941E-04 | -1.28065E-04 | 1.02269E-05 | 0 |
| 6 | -1 | -1.60581E-01 | 1.051E-01 | -5.51268E-02 | 1.96093E-02 | -9.97343E-03 | 4.66106E-03 | -9.38111E-04 |
| 7 | -13.2234 | -5.3605E-02 | 4.26331E-02 | -5.16468E-03 | -5.15517E-03 | 2.02829E-03 | -3.64831E-05 | -7.14047E-05 |
| 8 | -1 | 6.86188E-03 | -1.77352E-02 | 1.94171E-02 | -5.37792E-03 | -6.86504E-04 | 6.54031E-04 | -1.01965E-04 |
| 9 | -0.119102 | 1.25931E-02 | 1.17631E-03 | -3.16974E-03 | 4.54995E-03 | -2.05658E-03 | 4.74514E-04 | -4.98153E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.061 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the four elements follow from the table to all digits, but the
  printed focal length of the whole lens is 0.4 to 0.9 % longer than the calculated one in
  embodiments 2 to 5 alike. The patent must mean something slightly different.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.2 mm and the patent prints 4.24. The cause is not known; real rays
  focus sharply at the printed image plane. The tolerance of the expected value is wide enough for
  this.
