# Laser scanning lens, 3 elements, -500 mm

- lens: US5680244A/embodiment-5
- source: US5680244A
- example: Embodiment 5, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: -500
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Minolta Co., Ltd. from the patent "Scanning optical system". It has 3
elements and 2 aspheric surfaces. The focal length is -500 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.78 um.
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
| 1 | -142.864 | 10 | 1.51118 | element 1, asphere |
| 2 | 203.025 | 8 | air |  |
| 3 | 243.954 | 10 | 1.51118 | element 2 |
| 4 | 121.323 | 40 | air |  |
| 5 | 127.693 | 24 | 1.78571 | element 3 |
| 6 | 485.215 | -717.949969 | air | asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.025E-25 | -1.021E-08 | 1.013E-10 | -2.515E-13 |
| 6 | 0 | 9.191E-08 | 3.653E-12 | 4.666E-15 | -6.762E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -500 | mm | 2 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
