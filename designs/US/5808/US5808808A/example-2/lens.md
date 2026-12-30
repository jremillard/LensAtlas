# Wide-angle lens, 5 elements, 16.087 mm, f/2.85

- lens: US5808808A/example-2
- source: US5808808A
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.087
- f_number: 2.85
- half_field_deg: 53.37
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 16.087 mm at f/2.85, with a half field of
53.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.37 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.1323 | 3.311 | 1.67 / 57.33 | element 1, asphere |
| 2 | 14.4682 | 13.233 | air | asphere |
| 3 | 178.1089 | 3.082 | 1.84666 / 23.88 | element 2 |
| 4 | -235.7515 | 16.094 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 11.7987 | 1 | 1.80349 / 30.4 | element 3 |
| 7 | 6.5321 | 7.777 | 1.67 / 57.33 | element 4 |
| 8 | -55.1213 | 10.503 | air | asphere |
| 9 | -7.5141 | 2 | 1.5569 / 48.55 | element 5 |
| 10 | -13.2297 | 7.024702 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.0796E-05 | -7.0655E-08 | 4.8647E-11 | -3.8393E-16 |
| 2 | 0 | 4.78E-05 | 3.0958E-08 | 3.3067E-10 | -1.0766E-12 |
| 8 | 0 | 4.0069E-05 | -1.7837E-06 | 6.5836E-08 | -1.818E-09 |
| 10 | 0 | 6.3131E-05 | 2.7381E-07 | -2.1398E-12 | 1.7554E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.087 | mm | 0.0643 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints A10 of surface 8 as -0.10180 x 10^-8. With it the blur at 12 mm image
  height is 1.4 mm. With -0.18180 x 10^-8 it is 0.07 mm, and no other change of one digit does
  nearly as well, so that value is used.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
