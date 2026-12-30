# Camera lens, 4 elements, 1 mm

- lens: US7345830B2/example-2
- source: US7345830B2
- example: Example 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens". It has 4 elements and one
aspheric surface. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.07321 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.409 | 0.23958 | 1.496999 / 80 | 2 in the patent, element 1 |
| 2 | 3.8957 | 0.14642 | air | 3 in the patent |
| 3 | -0.425 | 0.12883 | 1.602929 / 28 | 4 in the patent, element 2, asphere |
| 4 | -0.9853 | 0.01718 | air | 5 in the patent |
| 5 | 0.6749 | 0.18062 | 1.508692 / 56 | 6 in the patent, element 3 |
| 6 | 0.668 | 0.06954 | air | 7 in the patent |
| 7 | 0.2611 | 0.15696 | 1.508692 / 56 | 8 in the patent, element 4 |
| 8 | 0.2666 | 0.12024 | air | 9 in the patent |
| 9 | infinity | 0.06871 | 1.51633 / 64.1 | 10 in the patent |
| 10 | infinity | 0.12299 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A7 | A8 | A9 |
|---|---|---|---|---|
| 3 | 0 | 1.14E+00 | -3.205E-01 | 2.248E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
