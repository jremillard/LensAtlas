# Camera lens, 4 elements, 1 mm

- lens: US3998527A/embodiment-2
- source: US3998527A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system with
a short overall length". It has 4 elements and one aspheric surface. The focal length is 1 mm.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.21729 | 0.1012 | 1.6228 / 57.1 | element 1 |
| 2 | -0.42111 | 0.0176 | 1.834 / 37.2 | element 2 |
| 3 | 0.36445 | 0.0945 | air |  |
| 4 | 1.12628 | 0.0491 | 1.66672 / 48.3 | element 3 |
| 5 | -0.55153 | 0.1012 | air |  |
| 6 | -0.16558 | 0.0434 | 1.51633 / 64.2 | element 4, asphere |
| 7 | -0.38325 | 0.503172 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.245E+01 | -5.946E+02 | 5.206E+04 | -3.086E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.446 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 is aspheric: the text says so, and prints its terms E, F, G and H behind the table
  (powers 4, 6, 8 and 10).
- `bf` is 0.5032 in the trace, printed S' = 0.446. That is a misprint. The patent also prints P =
  0.910, the length from the first surface to the image; less the lens itself, 0.407, this leaves
  0.503.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.