# Eyepiece, 4 elements, 16.65 mm

- lens: US9715085B2/embodiment-3
- source: US9715085B2
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.65
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by RICOH IMAGING COMPANY, LTD. from the patent "Eyepiece optical system". It has 4
elements and 5 aspheric surfaces. The focal length is 16.65 mm.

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
| 1 | -7.731 | 5.589 | 1.63278 / 23.3 | element 1, asphere |
| 2 | -11.893 | 0.104 | air |  |
| 3 | 11.78 | 5.939 | 1.52538 / 56.3 | element 2, asphere |
| 4 | -11.718 | 1.598 | air | asphere |
| 5 | -9.127 | 1.768 | 1.63278 / 23.3 | element 3, asphere |
| 6 | -763.903 | 1.208 | air |  |
| 7 | -46.617 | 4.393 | 1.52538 / 56.3 | element 4 |
| 8 | -10.427 | 14.19116 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.271E-04 | -6.176E-06 | 6.013E-07 | -1.114E-08 |
| 3 | 0 | -1.168E-04 | 1.096E-06 | -1.354E-08 | -1.83E-10 |
| 4 | 0 | 4.346E-04 | 7.328E-07 | 1.183E-08 | -5.137E-10 |
| 5 | 0 | 4.651E-04 | 1.506E-06 | -1.745E-08 | 1.867E-10 |
| 8 | 0 | 1.161E-04 | 1.067E-06 | -7.413E-09 | 8.186E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.65 | mm | 0.0666 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
