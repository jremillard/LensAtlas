# Camera lens, 3 elements, 51.11 mm, f/14.6

- lens: US11487050B2/lens-table-3
- source: US11487050B2
- example: Lens table 3, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.11
- f_number: 14.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Observation optical system and observation
apparatus including same". It has 3 elements and 2 aspheric surfaces. The focal length is 51.11 mm
at f/14.6, with a half field of 50 degrees.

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
| 2 | -129.97 | 1.2 | 1.634 / 23.9 | element 1, Fresnel surface |
| 3 | infinity | 0.46 | air |  |
| 4 | 976.71 | 20.02 | 1.5311 / 56 | element 2, asphere |
| 5 | -37.804 | 1 | air |  |
| 6 | 1140.401 | 17.35 | 1.5311 / 56 | element 3 |
| 7 | -58 | 47.34 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 3.80662E-06 | -1.6033E-08 | 1.45886E-11 |
| 7 | 0 | 2.75248E-06 | -1.49902E-09 | 1.96913E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.11 | mm | 0.204 | printed | lens table of Lens table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 47.34 | mm | 0.189 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 2 is a Fresnel surface. The table gives the smooth asphere; the patent calls it an ideal
  thin profile, so the real face is stepped and nearly flat. The distance from the eye to surface 2
  is 10 or 20 mm (half field 40 degrees at 20 mm).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
