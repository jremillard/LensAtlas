# Camera lens, 4 elements, 4.106 mm

- lens: US8498064B2/embodiment-9
- source: US8498064B2
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.106
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements with spherical surfaces only. The focal length is 4.106 mm.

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
| 1 | infinity | -0.16 | air | stop |
| 2 | 1.835 | 0.763 | 1.535 / 56.3 | element 1 |
| 3 | -5.223 | 0.03 | air | conic |
| 4 | -8.082 | 0.43 | 1.614 / 25.6 | element 2 |
| 5 | 4.013 | 0.931 | air |  |
| 6 | -5.185 | 0.894 | 1.535 / 56.3 | element 3, conic |
| 7 | -1.849 | 0.1 | air |  |
| 8 | 1.599 | 0.65 | 1.535 / 56.3 | element 4 |
| 9 | 0.772 | 0.382 | air |  |
| 10 | infinity | 0.1 | 1.518 / 64.1 |  |
| 11 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | 5 |
| 6 | 1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.106 | mm | 0.0164 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
