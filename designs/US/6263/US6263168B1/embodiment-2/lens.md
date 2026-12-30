# Eyepiece, 3 elements, 82 mm

- lens: US6263168B1/embodiment-2
- source: US6263168B1
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece optical system for a
single lens reflex camera". It has 3 elements and 5 aspheric surfaces. The focal length is 82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 77.68 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.767 | 2 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 293.051 | 1.401 | air | asphere |
| 3 | 20.337 | 4.056 | 1.49176 / 57.4 | element 2 |
| 4 | -28.722 | 3.265 | air | asphere |
| 5 | 29.331 | 4.5 | 1.58547 / 29.9 | element 3, asphere |
| 6 | 17.345 | 70.30098 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.941E-05 | 6.138E-08 |
| 2 | 0 | 1.926E-05 | 0 |
| 4 | 0 | 4.206E-05 | -1.605E-08 |
| 5 | 0 | -2.541E-06 | 0 |
| 6 | 0 | -1.444E-05 | 1.427E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82 | mm | 0.328 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
