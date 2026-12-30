# Camera lens, 8 elements, 28.25 mm, f/2.82

- lens: US5805359A/example-4
- source: US5805359A
- example: Example 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.25
- f_number: 2.82
- half_field_deg: 37.28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 28.25 mm at f/2.82, with a half field of 37.28
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.277 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.6312 | 2.33 | 1.48749 / 70.21 | element 1 |
| 2 | 16.2594 | 3.431 | air |  |
| 3 | 22.6416 | 4.835 | 1.84666 / 23.88 | element 2 |
| 4 | 22.0253 | 5.079 | air | asphere |
| 5 | 17.8591 | 6.032 | 1.80518 / 25.43 | element 3 |
| 6 | 8.998 | 3.916 | 1.56965 / 49.33 | element 4 |
| 7 | -48.7978 | 0.834 | air |  |
| 8 | infinity | 1.735 | air | stop |
| 9 | -18.0589 | 2.655 | 1.58215 / 42.09 | element 5 |
| 10 | 18.7548 | 4.472 | 1.7725 / 49.6 | element 6 |
| 11 | -22.6718 | 5.483 | air |  |
| 12 | 585.5052 | 2.502 | 1.741 / 52.65 | element 7 |
| 13 | -42.041 | 11.595 | air |  |
| 14 | -13.3155 | 0.95 | 1.48749 / 70.21 | element 8, asphere |
| 15 | -37.0931 | 9.796947 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 7.8002E-07 | -1.7613E-08 | 1.7098E-10 | -1.4588E-12 |
| 14 | 0.0561 | -5.0025E-05 | 8.0207E-07 | -7.1319E-09 | 2.4072E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.113 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
