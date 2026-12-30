# Camera lens, 4 elements, 45.59 mm, f/13.03

- lens: US11487050B2/lens-table-4
- source: US11487050B2
- example: Lens table 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.59
- f_number: 13.03
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Observation optical system and observation
apparatus including same". It has 4 elements and 4 aspheric surfaces. The focal length is 45.59 mm
at f/13.03, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | 4627.206 | 11.83 | 1.5311 / 56 | element 1, asphere |
| 3 | -45.008 | 1 | air |  |
| 4 | -102.526 | 2.5 | 1.64 / 23.5 | element 2, asphere, Fresnel surface |
| 5 | -500 | 1.2 | air |  |
| 6 | 122.504 | 9.67 | 1.5311 / 56 | element 3, asphere |
| 7 | -129.021 | 1 | air |  |
| 8 | 239.832 | 17.55 | 1.5311 / 56 | element 4 |
| 9 | -72.37 | 31.51 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.61041E-06 | 1.21044E-08 | -3.5296E-12 |
| 4 | 0 | 2.17893E-06 | -2.20791E-10 | 0 |
| 6 | 0 | -1.56415E-06 | 1.72159E-09 | -2.99784E-12 |
| 9 | 0 | 6.74838E-07 | -9.11601E-10 | 6.34371E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.59 | mm | 0.182 | printed | lens table of Lens table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 31.51 | mm | 0.126 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 is a Fresnel surface. The table gives the smooth asphere; the patent calls it an ideal
  thin profile, so the real face is stepped and nearly flat. The distance from the eye to surface 2
  is 10 or 20 mm (half field 41 degrees at 20 mm).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
