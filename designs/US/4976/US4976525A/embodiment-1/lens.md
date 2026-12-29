# Projection lens, 7 elements, 100 mm, f/1.1

- lens: US4976525A/embodiment-1
- source: US4976525A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for
projectors". It has 7 elements and 6 aspheric surfaces. The focal length is 100 mm at f/1.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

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
| 15 | infinity | -3.918337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 1 | -1.217151 | -2.32426E-11 | -6.73328E-15 | -4.10774E-18 |
| 2 | -0.9997439 | 5.00183E-12 | -4.5628E-15 | -3.63887E-19 |
| 3 | -0.9973097 | -9.12015E-11 | 5.46568E-14 | -3.68011E-18 |
| 4 | -0.9805197 | -5.43556E-12 | 9.5048E-15 | 1.27981E-18 |
| 11 | -1.0135108 | -9.6864E-11 | 3.42831E-13 | -2.38327E-16 |
| 12 | -1.00758191 | 5E-10 | 1.02137E-12 | -4.45E-16 |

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
