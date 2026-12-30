# Eyepiece, 4 elements, 16.33 mm

- lens: US9715085B2/embodiment-6
- source: US9715085B2
- example: Embodiment 6, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.33
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by RICOH IMAGING COMPANY, LTD. from the patent "Eyepiece optical system". It has 4
elements and 5 aspheric surfaces. The focal length is 16.33 mm.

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
| 1 | -9.831 | 5.703 | 1.63278 / 23.3 | element 1, asphere |
| 2 | -12.822 | 0.102 | air |  |
| 3 | 16.792 | 5.489 | 1.52538 / 56.3 | element 2, asphere |
| 4 | -9.121 | 1.549 | air | asphere |
| 5 | -8.32 | 1.734 | 1.63278 / 23.3 | element 3, asphere |
| 6 | -368.548 | 1.124 | air |  |
| 7 | -45.886 | 4.62 | 1.52538 / 56.3 | element 4 |
| 8 | -9.979 | 13.725126 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.799E-04 | -2.918E-06 | 2.131E-07 | -2.541E-09 |
| 3 | 0 | -6.763E-05 | -1.996E-06 | 1.147E-07 | -1.439E-09 |
| 4 | 0 | 4.375E-04 | 1.453E-06 | 7.849E-08 | -1.053E-09 |
| 5 | 0 | 5.088E-04 | 5.31E-06 | -1.182E-07 | 1.359E-09 |
| 8 | 0 | 1.2E-04 | 7.596E-07 | -8.277E-09 | 1.195E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.33 | mm | 0.0653 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
