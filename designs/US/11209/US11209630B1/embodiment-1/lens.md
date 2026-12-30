# Camera lens, 7 elements, 6.821 mm

- lens: US11209630B1/embodiment-1
- source: US11209630B1
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.821
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optrics Solutions Pte. Ltd. from the patent "Camera optical lens comprising
seven lenses of +-+-+- refractive powers". It has 7 elements with spherical surfaces only. The focal
length is 6.821 mm.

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
| 1 | 2.542 | 0.943 | 1.545 / 55.81 | element 1 |
| 2 | 19.427 | 0.04 | air |  |
| 3 | 7.743 | 0.24 | 1.67 / 19.39 | element 2 |
| 4 | 3.574 | 0.491 | air |  |
| 5 | 13.163 | 0.294 | 1.67 / 19.39 | element 3 |
| 6 | 12.506 | 0.312 | air |  |
| 7 | 28.826 | 0.637 | 1.545 / 55.81 | element 4 |
| 8 | -38.117 | 0.678 | air |  |
| 9 | 8.138 | 0.497 | 1.5661 / 37.71 | element 5 |
| 10 | 4.699 | 0.338 | air |  |
| 11 | 3.195 | 0.749 | 1.545 / 55.81 | element 6 |
| 12 | 11.811 | 0.945 | air |  |
| 13 | -19.208 | 0.629 | 1.5346 / 55.69 | element 7 |
| 14 | 3.88 | 0.305 | air |  |
| 15 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 16 | infinity | 0.589 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.821 | mm | 0.0273 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
