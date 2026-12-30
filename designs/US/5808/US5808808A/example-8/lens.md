# Wide-angle lens, 4 elements, 20.05 mm, f/2.88

- lens: US5808808A/example-8
- source: US5808808A
- example: Example 8, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.05
- f_number: 2.88
- half_field_deg: 47.17
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 4
elements and 3 aspheric surfaces. The focal length is 20.05 mm at f/2.88, with a half field of 47.17
degrees.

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
- Half field: 47.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.8109 | 12.02 | 1.801 / 34.97 | element 1, asphere |
| 2 | 9.5754 | 16.964 | air |  |
| 3 | infinity | 0.9 | air | stop |
| 4 | 12.3405 | 4.279 | 1.84666 / 23.88 | element 2 |
| 5 | 7.3893 | 4.388 | 1.6516 / 58.52 | element 3 |
| 6 | -23.2374 | 11.898 | air | asphere |
| 7 | -8.6983 | 2 | 1.497 / 81.61 | element 4 |
| 8 | -13.7022 | 7.081548 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.2315E-07 | -6.9333E-09 | 1.0829E-11 | -2.9832E-14 |
| 6 | 0 | 9.6497E-05 | 4.0701E-07 | -1.6259E-09 | -9.5513E-12 |
| 8 | 0 | 7.9854E-05 | -8.2164E-08 | 6.2832E-11 | 1.5176E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.05 | mm | 0.0802 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
