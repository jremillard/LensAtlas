# Eyepiece, 4 elements, 82 mm

- lens: US6253033B1/table-1
- source: US6253033B1
- example: Table 1, in text.md
- type: eyepiece
- elements: 4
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
single lens reflex camera". It has 4 elements and 3 aspheric surfaces. The focal length is 82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 76.03 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.121 | 2.53 | 1.49176 / 57.4 | element 1, asphere |
| 2 | 118.877 | 1.642 | air |  |
| 3 | -33.979 | 1.5 | 1.58547 / 29.9 | element 2 |
| 4 | 31.492 | 1.368 | air |  |
| 5 | 32.03 | 2.823 | 1.58547 / 29.9 | element 3 |
| 6 | -40.007 | 2.238 | air | asphere |
| 7 | 16.62 | 3.072 | 1.58547 / 29.9 | element 4 |
| 8 | 15.001 | 70.707594 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 7.642E-06 |
| 6 | 0 | -1.443E-06 |
| 8 | 0 | 1.843E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82 | mm | 0.328 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 4, 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
