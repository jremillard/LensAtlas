# Camera lens, 7 elements, 4.005 mm

- lens: US12366731B2/embodiment-1
- source: US12366731B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.005
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements with spherical surfaces only. The focal length is 4.005 mm.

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
| 1 | 23.041 | 1.559 | 1.883 / 40.81 | element 1 |
| 2 | 4.62 | 4.712 | air |  |
| 3 | -8.99 | 5 | 1.7504 / 45.51 | element 2 |
| 4 | -36.283 | 0.1 | air |  |
| 5 | 17.952 | 2.828 | 1.883 / 40.81 | element 3 |
| 6 | -18.67 | 1.636 | air |  |
| 7 | 8.908 | 3.522 | 1.4378 / 94.52 | element 4 |
| 8 | -15.24 | 0.11 | air |  |
| 9 | 7.214 | 2.58 | 1.497 / 81.61 | element 5 |
| 10 | -9.646 | 0 | air |  |
| 11 | -9.646 | 0.7 | 1.8081 / 22.76 | element 6 |
| 12 | 9.587 | 1.256 | air |  |
| 13 | 10.996 | 3.213 | 1.5267 / 76.46 | element 7 |
| 14 | -179.802 | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.5233 / 54.52 |  |
| 16 | infinity | 0.9 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.17 |  |
| 18 | infinity | 0.987 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.005 | mm | 0.016 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
