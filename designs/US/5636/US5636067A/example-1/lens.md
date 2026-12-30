# Camera lens, 5 elements, 35 mm, f/2.87

- lens: US5636067A/example-1
- source: US5636067A
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 35
- f_number: 2.87
- half_field_deg: 31.31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking lens system". It has 5 elements
and 2 aspheric surfaces. The focal length is 35 mm at f/2.87, with a half field of 31.31 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d10 |
|---|---|---|---|
| 1 | infinity | 3.815 | 22.508199 |
| 2 | 309.91 | 4.073 | 26.889 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0012 | 5.213 | 1.816 / 46.62 | element 1, asphere |
| 2 | 69.39 | 0.3 | air |  |
| 3 | 43.5162 | 1 | 1.68893 / 31.08 | element 2 |
| 4 | 9.2531 | d4 | air |  |
| 5 | infinity | 1.701 | air | stop |
| 6 | 33.8582 | 4.157 | 1.7725 / 49.66 | element 3 |
| 7 | -9.6394 | 0.9 | 1.53256 / 45.91 | element 4 |
| 8 | 22.7996 | 0.883 | air |  |
| 9 | 57.0686 | 1.594 | 1.51633 / 64.15 | element 5 |
| 10 | -1634.9132 | d10 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.2197E-05 | -2.4382E-07 | 5.3145E-10 | -1.265E-11 |
| 10 | 0 | 2.4976E-05 | -1.9609E-07 | 3.7291E-09 | 6.9329E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.51 | mm | 0.09 | printed | lens table of Example 1 in text.md |
| magnification_2 | magnification | position 2 | -0.125 |  | 0.0013 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
