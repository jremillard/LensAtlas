# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-13
- source: US4767201A
- example: Embodiment 13 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.1
degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.48 | 8.33 | 1.60311 / 60.7 | element 1 |
| 2 | 54.317 | 3.24 | air |  |
| 3 | -50.564 | 1.62 | 1.84666 / 23.9 | element 2, asphere |
| 4 | 74.154 | 3.64 | air |  |
| 5 | 70.278 | 6.33 | 1.62004 / 36.3 | element 3 |
| 6 | -51.826 | 21.77 | air |  |
| 7 | -16.427 | 2.59 | 1.492 / 55 | element 4, asphere |
| 8 | -24.45 | 45.67 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.0297195 | 4.98558E-03 | 0 | -1.11677E-06 | -1.45536E-07 | 4.08159E-09 | 1.51845E-10 | 3.38403E-12 | 6.67456E-14 | 1.27504E-15 |
| 7 | -0.078176 | -2.37403E-03 | 0 | -7.21552E-07 | -1.08063E-08 | -1.17586E-10 | -7.95713E-13 | 2.52428E-15 | 0 | 5.23919E-18 |
| 8 | -1.09095 | -5.34482E-05 | -5.21884E-06 | -5.28634E-06 | -2.1052E-07 | 5.27104E-10 | 4.91287E-11 | -1.10169E-11 | -1.4002E-13 | -7.29674E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 13 in text.md |
| bf | paraxial focus from the last surface |  | 45.67 | mm | 0.6 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A2 (power 4) of surface 3 is printed with the exponent D-03. D-06 is meant: with it the
  printed displacement of the surface, -0.2868 x 10^-3 of the focal length at height 0.1 f, follows
  exactly.
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
