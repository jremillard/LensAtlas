# Reproduction lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-68
- source: US5311364A
- example: Example 68, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43
- f_number: 3
- half_field_deg: 20
- magnification: -0.1102
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Reading lens for scanner". It has 6
elements and 2 aspheric surfaces. The focal length is 43 mm at f/3, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 411.337 from surface 1.
- Stop: 5.0455 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.15 | 7.072 | 1.816 / 46.6 | element 1 |
| 2 | 115.568 | 2.212 | 1.84001 / 24.08 | element 2 |
| 3 | 35.289 | 0.364 | air | asphere |
| 4 | 13.519 | 2.319 | 1.847 / 23.9 | element 3 |
| 5 | 9.961 | 10.091 | air |  |
| 6 | -8.904 | 1.92 | 1.847 / 23.9 | element 4 |
| 7 | -11.439 | 0.324 | air |  |
| 8 | -87.428 | 2.198 | 1.83128 / 24.31 | element 5, asphere |
| 9 | 123.148 | 5.524 | 1.81963 / 45.79 | element 6 |
| 10 | -20.584 | 28.715 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.148534 | 5.4488E-07 | -4.46336E-09 | -3.08116E-11 | 4.6951E-13 |
| 8 | 2.192532 | -4.6166E-07 | 3.37438E-09 | 1.00874E-11 | 2.93553E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | lens table of Example 68 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1102, like the distance of the
  image.
- Stop: the text says that it is between the third and the fourth lens.
