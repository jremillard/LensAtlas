# Camera lens, 7 elements, 4.735 mm

- lens: US12481130B2/embodiment-1
- source: US12481130B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.735
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements with spherical surfaces only. The focal length is 4.735 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.084 | 0.809 | 1.545 / 55.81 | element 1 |
| 2 | 12.064 | 0.196 | air |  |
| 3 | 13.483 | 0.24 | 1.67 / 19.39 | element 2 |
| 4 | 4.236 | 0.268 | air |  |
| 5 | 6.29 | 0.24 | 1.67 / 19.39 | element 3 |
| 6 | 6.496 | 0.241 | air |  |
| 7 | 21.26 | 0.534 | 1.545 / 55.81 | element 4 |
| 8 | 16.733 | 0.159 | air |  |
| 9 | 5.201 | 0.4 | 1.5661 / 37.71 | element 5 |
| 10 | 4.597 | 0.255 | air |  |
| 11 | 2.591 | 0.593 | 1.545 / 55.81 | element 6 |
| 12 | -10.715 | 0.669 | air |  |
| 13 | -5.065 | 0.39 | 1.5346 / 55.69 | element 7 |
| 14 | 2.807 | 0.204 | air |  |
| 15 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 16 | infinity | 0.481 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.735 | mm | 0.0189 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
