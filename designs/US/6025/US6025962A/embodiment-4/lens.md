# Zoom lens, 18 elements, 7.8 mm

- lens: US6025962A/embodiment-4
- source: US6025962A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 7.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with an anti-vibration function". It has
18 elements and one aspheric surface. The focal length is 7.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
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
| 1 | 74.8142 | 1 | 1.804581 / 25.5 | element 1 |
| 2 | 29.4552 | 10 | 1.593189 / 67.87 | element 2 |
| 3 | -534.6712 | 0.05 | air |  |
| 4 | 25.9415 | 6.5 | 1.772789 / 49.45 | element 3 |
| 5 | 65.6311 | 0.7 | air |  |
| 6 | 38.204 | 1.2 | 1.840421 / 43.35 | element 4, asphere |
| 7 | 7.3562 | 4 | air |  |
| 8 | -18.6604 | 0.6 | 1.796681 / 45.37 | element 5 |
| 9 | 31.5935 | 0.05 | air |  |
| 10 | 18.6012 | 2.3 | 1.740771 / 27.63 | element 6 |
| 11 | -15.0747 | 0.5 | air |  |
| 12 | -12.5393 | 0.6 | 1.796681 / 45.37 | element 7 |
| 13 | 39.551 | 1.25 | 1.860741 / 23.01 | element 8 |
| 14 | 464.2878 | 10.00001 | air |  |
| 15 | 894.5325 | 3 | 1.61272 / 58.54 | element 9 |
| 16 | -11.1768 | 1 | 1.772789 / 49.45 | element 10 |
| 17 | -26.5149 | 0.054 | air |  |
| 18 | 40.4833 | 2 | 1.772789 / 49.45 | element 11 |
| 19 | -33.172 | 1 | air |  |
| 20 | -21.7501 | 1 | 1.713 / 53.93 | element 12 |
| 21 | 26.8789 | 1 | air |  |
| 22 | 18.6351 | 0.8 | 1.713 / 53.93 | element 13 |
| 23 | 10.7754 | 3.5 | 1.595071 / 35.51 | element 14 |
| 24 | 68.3527 | 9.27228 | air |  |
| 25 | 31.2383 | 2.9472 | 1.713 / 53.93 | element 15 |
| 26 | -58.8526 | 0.1 | air |  |
| 27 | 238.5897 | 0.8 | 1.804581 / 25.5 | element 16 |
| 28 | 13.0508 | 4.0768 | 1.593189 / 67.87 | element 17 |
| 29 | 267.5593 | 0.1 | air |  |
| 30 | 21.52 | 3.8516 | 1.603001 / 65.42 | element 18 |
| 31 | -47.2216 | 20.9999 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.8156E-05 | 1.287E-07 | -3.2011E-09 | 1.4163E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.99985 | mm | 0.084 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 14, 19, 24 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
