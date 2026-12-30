# Wide-angle lens, 5 elements, f/1.8

- lens: US10809493B2/table-9
- source: US10809493B2
- example: Table 9, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.8
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Rays Optics Inc. from the patent "Optical lens". It has 5 elements and 2
aspheric surfaces. The patent prints no focal length; the table gives 5.024 mm at f/1.8, with a half field of 53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 2.791.
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.989 | 3.01 | 1.814 / 40 | element 1, asphere |
| 2 | 1.828 | 3.212 | air | asphere |
| 3 | 10.922 | 4.052 | 1.835 / 42.714 | element 2 |
| 4 | -8.21 | 1.049 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 6.812 | 2.75 | 1.5 / 81.608 | element 3 |
| 7 | -4.934 | 0.116 | air |  |
| 8 | -4.794 | 0.6 | 1.946 / 17.984 | element 4 |
| 9 | -15.086 | 2.291 | air |  |
| 10 | 6.907 | 1.762 | 1.883 / 40.765 | element 5 |
| 11 | 17.579 | 2.057 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.734E-03 | -1.051E-04 | -6.441E-06 | 6.945E-07 | -1.922E-08 | 4.94E-11 |
| 2 | -1.23 | 6.52E-04 | -7.479E-04 | -9.899E-05 | 5.398E-05 | -6.672E-06 | 2.843E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 2.057 | mm | 0.1 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.024 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 1.8.
