# Eyepiece, 3 elements, 79.2 mm

- lens: US6263168B1/embodiment-5
- source: US6263168B1
- example: Embodiment 5, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 79.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece optical system for a
single lens reflex camera". It has 3 elements and 3 aspheric surfaces. The focal length is 79.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 77.86 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.501 | 1.8 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 96.2 | 1.389 | air |  |
| 3 | 21.95 | 3.85 | 1.49176 / 57.4 | element 2 |
| 4 | -31.137 | 3.035 | air | asphere |
| 5 | 22.49 | 5.3 | 1.58547 / 29.9 | element 3 |
| 6 | 15 | 65.500538 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 4.86E-06 | 3.23E-08 |
| 4 | 0 | 4.55E-05 | -5.2E-08 |
| 6 | 0 | -2.87E-05 | 2.37E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.2 | mm | 0.317 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
