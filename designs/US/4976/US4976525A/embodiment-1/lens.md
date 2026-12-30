# Projection lens, 7 elements, 100 mm, f/1.1

- lens: US4976525A/embodiment-1
- source: US4976525A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.1
- half_field_deg: not given
- magnification: -0.0441
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for
projectors". It has 7 elements and 6 aspheric surfaces. The focal length is 100 mm at f/1.1. It is
used at a magnification of -0.0441.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2392.01 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.42 | 6.43 | 1.49217 / 57.2 | element 1, asphere |
| 2 | 428.57 | 35.19 | air | asphere |
| 3 | -96.43 | 5.71 | 1.49217 / 57.2 | element 2, asphere |
| 4 | -95.664 | 13.33 | air | asphere |
| 5 | 394.3 | 22.64 | 1.59143 / 61.2 | element 3 |
| 6 | -72.15 | 2.5 | 1.72311 / 29.5 | element 4 |
| 7 | -642.64 | 1.5 | air |  |
| 8 | 69.686 | 20.29 | 1.59143 / 61.2 | element 5 |
| 9 | -751.86 | 24.04 | air |  |
| 10 | 636.07 | 5 | 1.49217 / 57.2 | element 6 |
| 11 | -587.77 | 31.97 | air | asphere |
| 12 | -39.477 | 3 | 1.49217 / 57.2 | element 7, asphere |
| 13 | infinity | 3.76 | air |  |
| 14 | infinity | 12.19 | 1.54 |  |
| 15 | infinity | 0.4862702 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.217151 | -2.08279E-07 | -2.32426E-11 | -6.73328E-15 | -4.10774E-18 |
| 2 | 0.0002561 | 1.54313E-07 | 5.00183E-12 | -4.5628E-15 | -3.63887E-19 |
| 3 | 0.0026903 | 2.38347E-07 | -9.12015E-11 | 5.46568E-14 | -3.68011E-18 |
| 4 | 0.0194803 | -1.4612E-07 | -5.43556E-12 | 9.5048E-15 | 1.27981E-18 |
| 11 | -0.0135108 | 8.36018E-07 | -9.6864E-11 | 3.42831E-13 | -2.38327E-16 |
| 12 | -0.00758191 | 9.41042E-07 | -5E-10 | 1.02137E-12 | -4.45E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification 22.7, from the tube to the screen, and no object distance. The
  table starts at the screen, so the magnification here is -1/22.7. The object distance and the last
  thickness are calculated from it.
- Index: The text says that the refractive index is at the e line.
- The patent prints a2 = 5.0000e-10 for surface 12. The minus sign is probably lost: the other three
  embodiments print -3.3e-10 to -5.9e-10 at the same place, and with it the blur over the field
  falls from 0.25 to 0.16.
