# Camera lens, 9 elements, 8.15 mm, f/2.88

- lens: US12455431B2/example-7
- source: US12455431B2
- example: Example 7, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 8.15
- f_number: 2.88
- half_field_deg: 39.62
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image capturing
apparatus including the same". It has 9 elements and 5 aspheric surfaces. The focal length is 8.15
mm at f/2.88, with a half field of 39.62 degrees. The table gives it focused at infinity and at one
near distance, to a magnification of -0.095.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.62 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d14 | d16 |
|---|---|---|---|
| 1 | infinity | 1.66 | 2.72 |
| 2 | 80.595 | 2.65 | 1.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.048 | 0.95 | 1.90043 / 37.4 | element 1 |
| 2 | 18.98 | 0.36 | air |  |
| 3 | 15.515 | 0.4 | 1.497 / 81.6 | element 2 |
| 4 | 3.442 | 3.44 | air |  |
| 5 | -7.034 | 0.35 | 1.6398 / 34.5 | element 3 |
| 6 | 9.868 | 1.78 | 1.883 / 40.8 | element 4 |
| 7 | -8.501 | 0.8 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 9.932 | 3.16 | 1.55332 / 71.7 | element 5, asphere |
| 10 | -11.3 | 0.55 | air | asphere |
| 11 | -11.094 | 0.35 | 1.69895 / 30.1 | element 6 |
| 12 | 16.182 | 0.33 | air |  |
| 13 | 10.346 | 1.84 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -13.304 | d14 | air | asphere |
| 15 | -169.196 | 0.4 | 1.95375 / 32.3 | element 8 |
| 16 | 20.16 | d16 | air |  |
| 17 | 28.135 | 2.7 | 1.5316 / 55.8 | element 9, asphere |
| 18 | -135.241 | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.71 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.28833E-03 | 1.11092E-05 | -1.34891E-05 | 0 |
| 10 | 0 | -5.99816E-03 | 3.16302E-04 | -1.55071E-05 | 0 |
| 13 | 0 | -3.63957E-03 | 1.34216E-04 | 1.35269E-06 | 0 |
| 14 | 0 | 6.12152E-04 | -4.63321E-05 | 6.85976E-06 | -3.34102E-08 |
| 17 | 0 | 2.70834E-04 | 6.6823E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.15 | mm | 0.0326 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.07 | mm | 0.0123 | printed | lens table of Example 7 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.0071 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 14, 16 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
