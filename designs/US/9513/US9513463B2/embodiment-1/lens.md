# Camera lens, 4 elements, 1.53 mm

- lens: US9513463B2/embodiment-1
- source: US9513463B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.53
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Photographic lens and electronic
apparatus". It has 4 elements with spherical surfaces only. The focal length is 1.53 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.443 | 0.475 | 1.545 / 56.1 | element 1, stop |
| 2 | -1.339 | 0.03 | air |  |
| 3 | 16.227 | 0.2 | 1.64 / 23.2 | element 2 |
| 4 | 1.366 | 0.157 | air |  |
| 5 | -1.844 | 0.448 | 1.545 / 56.1 | element 3 |
| 6 | -0.766 | 0.03 | air |  |
| 7 | 0.755 | 0.332 | 1.545 / 56.1 | element 4 |
| 8 | 0.459 | 0.228 | air |  |
| 9 | infinity | 0.11 | 1.517 / 64.2 |  |
| 10 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.53 | mm | 0.00612 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
