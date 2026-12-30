# Wide-angle lens, 2 elements, 55.16 mm

- lens: US11487050B2/lens-table-2
- source: US11487050B2
- example: Lens table 2, in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55.16
- f_number: not given
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
observation apparatus including same". It has 2 elements and 2 aspheric surfaces. The focal length
is 55.16 mm, with a half field of 57.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 57.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | infinity | 0.8 | 1.49 / 55 |  |
| 3 | infinity | 1 | air |  |
| 4 | -265.909 | 13.39 | 1.5311 / 56 | element 1, asphere |
| 5 | -36.393 | 0.2 | air | asphere |
| 6 | 1964.346 | 3 | 1.5311 / 56 | element 2 |
| 7 | -105 | 54.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -6.79879E-07 | 4.81597E-09 | -1.81252E-12 |
| 5 | 0 | 2.76286E-06 | -4.27243E-09 | 8.19904E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.16 | mm | 0.221 | printed | lens table of Lens table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 54.56 | mm | 0.218 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
