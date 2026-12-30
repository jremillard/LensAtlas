# Camera lens, 3 elements, 5.41 mm, f/2.8

- lens: US5940219A/example-2
- source: US5940219A
- example: TABLES 3 and 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.41
- f_number: 2.8
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 3 elements and
4 aspheric surfaces. The focal length is 5.41 mm at f/2.8, with a half field of 21.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4533 | 0.8 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 3.5023 | 1.23 | air | asphere |
| 3 | -2.2603 | 1.58 | 1.49018 / 57.8 | element 2, asphere |
| 4 | -2.2727 | 0.2 | air | asphere |
| 5 | 3.531 | 2.94 | 1.7433 / 49.2 | element 3 |
| 6 | 4.5618 | 3.344178 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.622199E-03 | -1.17223E-05 | -2.432723E-09 | -1.155888E-11 |
| 2 | 0 | -1.710719E-03 | 5.536147E-06 | -1.319E-09 | -1.157214E-11 |
| 3 | 0 | 2.069173E-03 | -4.753103E-06 | -2.136551E-09 | -1.162078E-11 |
| 4 | 0 | 7.432929E-03 | -9.71479E-06 | -1.018238E-09 | -1.155505E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.036 | printed | TABLES 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic factor K is printed as 1.00000, which means a sphere here (1 + the usual conic
  constant).
- The table was read by an AI from the text of the patent and traced before it was taken.
