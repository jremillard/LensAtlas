# Optical disc lens or collimator, 7 elements, 8 mm

- lens: US6898024B2/example-4
- source: US6898024B2
- example: Example 4, in text.md
- type: optical disc lens or collimator
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 8
- numerical_aperture: 0.75
- half_field_deg: not given
- wavelength_um: 0.405
- reading: program

## Description

An optical disc lens or collimator by PENTAX Corporation from the patent "Optical system for optical
pickup employing coma compensating element". It has 7 elements and 2 aspheric surfaces. The focal
length is 8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.405 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12. The patent prints the
  numerical aperture, 0.75, and no F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.5066 | coma compensating element, asphere |
| 2 | infinity | 1.75 | air | asphere |
| 3 | 33.4 | 4 | 1.4464 | element 1 |
| 4 | -10.7 | 1 | 1.5343 | element 2 |
| 5 | -120 | 0.1 | air |  |
| 6 | 9.49 | 6 | 1.4464 | element 3 |
| 7 | -10.7 | 1 | 1.5343 | element 4 |
| 8 | 120 | 0.1 | air |  |
| 9 | 6.37 | 2.5 | 1.5072 | element 5 |
| 10 | 11.68 | 0.1 | air |  |
| 11 | 3.43 | 2.5 | 1.5072 | element 6 |
| 12 | 2.94 | 0.47 | air |  |
| 13 | 6.59 | 1.5 | 1.6053 | element 7 |
| 14 | 11.57 | 0.7 | air | to the image |

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -1.0E-05 |
| 2 | 0 | -1.0E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
