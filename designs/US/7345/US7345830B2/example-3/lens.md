# Camera lens, 4 elements, 1 mm

- lens: US7345830B2/example-3
- source: US7345830B2
- example: Example 3, in text.md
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
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5371 | 0.16244 | 1.469689 / 78 | element 1, asphere |
| 2 | -1.8316 | 0.01722 | air |  |
| 3 | infinity | 0.24136 | air | stop |
| 4 | -0.3687 | 0.12928 | 1.608166 / 28 | element 2 |
| 5 | -0.9144 | 0.01722 | air |  |
| 6 | 0.424 | 0.17937 | 1.51081 / 56 | element 3 |
| 7 | 0.4216 | 0.0501 | air |  |
| 8 | 0.2767 | 0.14684 | 1.51081 / 56 | element 4 |
| 9 | 0.3235 | 0.12054 | air |  |
| 10 | infinity | 0.06888 | 1.518249 / 64.1 |  |
| 11 | infinity | 0.12192 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A9 | A10 |
|---|---|---|---|---|
| 1 | 0 | 3.213E+00 | -5.704E-01 | 4.783E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
