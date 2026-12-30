# Camera lens, 4 elements, 4.3 mm

- lens: US8498064B2/embodiment-7
- source: US8498064B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements with spherical surfaces only. The focal length is 4.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.154 | air | stop |
| 2 | 1.855 | 0.723 | 1.535 / 56.3 | element 1 |
| 3 | -6.475 | 0.038 | air | conic |
| 4 | -50.724 | 0.597 | 1.64 / 23.3 | element 2 |
| 5 | 3.319 | 0.806 | air |  |
| 6 | -4.834 | 0.918 | 1.535 / 56.3 | element 3, conic |
| 7 | -1.566 | 0.176 | air |  |
| 8 | 3.354 | 0.63 | 1.535 / 56.3 | element 4 |
| 9 | 0.986 | 0.362 | air |  |
| 10 | infinity | 0.1 | 1.518 / 64.1 |  |
| 11 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | 5 |
| 6 | 1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
