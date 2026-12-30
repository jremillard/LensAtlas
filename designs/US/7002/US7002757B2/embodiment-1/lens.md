# Camera lens, 4 elements, 1 mm, f/5.6

- lens: US7002757B2/embodiment-1
- source: US7002757B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Single-focus lens for electronic still
cameras". It has 4 elements and 4 aspheric surfaces. The focal length is 1 mm at f/5.6, with a half
field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2672 | 0.21474 | 1.84666 / 23.8 | element 1 |
| 2 | 1.7472 | 0.32888 | air |  |
| 3 | -0.4666 | 0.27894 | 1.4902 / 57.5 | element 2, asphere |
| 4 | -0.5653 | 0.30941 | air | asphere |
| 5 | infinity | 0.15086 | air | stop |
| 6 | -2.0764 | 0.67664 | 1.62299 / 58.1 | element 3 |
| 7 | -0.6013 | 0.02863 | air |  |
| 8 | 0.4987 | 0.17179 | 1.4902 / 57.5 | element 4, asphere |
| 9 | 0.4485 | 0.57947 | air | asphere |
| 10 | infinity | 0.1861 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.005842 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.1431 | 4.9672E+00 | -4.2644E+00 | 5.148E+00 | 1.3512E+02 |
| 4 | -1.7219 | 2.6841E+00 | 4.7214E+00 | -1.5257E+02 | 3.9275E+02 |
| 8 | -3.4069 | 3.1824E+00 | -1.7944E+01 | 1.0571E+01 | -3.6334E+01 |
| 9 | -2.6567 | 4.725E+00 | -2.654E+01 | 1.6592E+01 | 2.6011E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
