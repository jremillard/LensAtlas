# Endoscope objective, 6 elements, 1 mm

- lens: US9182585B2/lens-table-3
- source: US9182585B2
- example: Lens table 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5353 | 1.883 / 40.76 | element 1 |
| 2 | 1.1348 | 0.5233 | air |  |
| 3 | infinity | 0.1337 | air |  |
| 4 | -5.5758 | 1.2513 | 2.0033 / 28.27 | element 2 |
| 5 | -2.5855 | 0.5342 | air |  |
| 6 | -34.9936 | 0.3156 | 1.48749 / 70.23 | element 3 |
| 7 | infinity | 0.0669 | air |  |
| 8 | infinity | 0.9056 | air |  |
| 9 | -7.109 | 0.6044 | 1.883 / 40.76 | element 4 |
| 10 | -2.2737 | 0.0439 | air |  |
| 11 | 3.6328 | 0.9594 | 1.6968 / 55.53 | element 5 |
| 12 | -1.7382 | 0.4014 | 1.92286 / 18.9 | element 6 |
| 13 | -7.3173 | 0.1338 | air |  |
| 14 | infinity | 0.4148 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.5432 | air |  |
| 16 | infinity | 0.8029 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.0134 | 1.513 / 63.01 |  |
| 18 | infinity | 0.8029 | 1.506 / 60 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
