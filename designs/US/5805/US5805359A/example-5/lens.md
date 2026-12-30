# Camera lens, 10 elements, 28.25 mm, f/2.82

- lens: US5805359A/example-5
- source: US5805359A
- example: Example 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.25
- f_number: 2.82
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 28.25 mm at f/2.82, with a half field of 37.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.503 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.3997 | 3.2 | 1.617 / 62.8 | element 1 |
| 2 | 14.7518 | 7.344 | air | asphere |
| 3 | 21.6666 | 7.11 | 1.6668 / 33.04 | element 2 |
| 4 | 35.1779 | 3.117 | air |  |
| 5 | 40.7851 | 4.192 | 1.795 / 45.29 | element 3, asphere |
| 6 | -18.7082 | 1.2 | 1.62045 / 38.12 | element 4 |
| 7 | 10.2699 | 3.974 | 1.497 / 81.61 | element 5 |
| 8 | 62.8082 | 0.808 | air |  |
| 9 | infinity | 0.583 | air | stop |
| 10 | -212.1168 | 1.5 | 1.58313 / 59.38 | element 6 |
| 11 | 14.33 | 4.556 | 1.741 / 52.65 | element 7 |
| 12 | -19.3044 | 0.15 | air |  |
| 13 | -67.0967 | 1 | 1.6727 / 32.1 | element 8 |
| 14 | 52.4027 | 1.982 | 1.7725 / 49.6 | element 9 |
| 15 | -304.9685 | 14.384 | air |  |
| 16 | -11.5442 | 1.2 | 1.6583 / 57.33 | element 10 |
| 17 | -18.3544 | 9.749316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.271E-06 | -4.8022E-08 | 4.0963E-10 | -1.2681E-12 |
| 5 | 0 | -3.2015E-05 | -1.6426E-07 | 5.6575E-10 | -5.2037E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.113 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
