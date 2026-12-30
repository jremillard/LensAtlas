# Camera lens, 4 elements, 1 mm

- lens: US7345830B2/example-4
- source: US7345830B2
- example: Example 4, in text.md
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
- Stop: 0.076205 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3689 | 0.24012 | 1.472819 / 77.6 | 2 in the patent, element 1, asphere |
| 2 | 17.3941 | 0.15241 | air | 3 in the patent |
| 3 | -0.4706 | 0.12772 | 1.609211 / 27.2 | 4 in the patent, element 2 |
| 4 | -1.2983 | 0.01948 | air | 5 in the patent |
| 5 | 0.7869 | 0.14115 | 1.512221 / 56.2 | 6 in the patent, element 3 |
| 6 | 0.9131 | 0.03576 | air | 7 in the patent |
| 7 | 0.3385 | 0.16252 | 1.512221 / 56.2 | 8 in the patent, element 4 |
| 8 | 0.2711 | 0.13636 | air | 9 in the patent |
| 9 | infinity | 0.05844 | 1.518249 / 64.1 | 10 in the patent |
| 10 | infinity | 0.08026 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A8 | A9 | A10 |
|---|---|---|---|---|
| 1 | 0 | 2.484E+00 | -3.093E-01 | 8.787E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
