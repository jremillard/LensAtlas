# Camera lens, 7 elements, 100 mm

- lens: US3992086A/embodiment-2
- source: US3992086A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact retrofocus-type wide-angle
photographic lens system". It has 7 elements with spherical surfaces only. The focal length is 100
mm, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.475 | 14.29 | 1.7352 / 41.08 | element 1 |
| 2 | 160.012 | 0.36 | air |  |
| 3 | 85.458 | 5.36 | 1.50378 / 66.81 | element 2 |
| 4 | 35.556 | 14.61 | air |  |
| 5 | 109.514 | 5.36 | 1.64 / 60.25 | element 3 |
| 6 | 37.124 | 11.29 | air |  |
| 7 | 76.508 | 44.46 | 1.6779 / 53.36 | element 4 |
| 8 | -72.651 | 7.14 | air |  |
| 9 | -74.912 | 10.93 | 1.72825 / 28.46 | element 5 |
| 10 | 193.104 | 4.61 | air |  |
| 11 | -170.43 | 8.93 | 1.64 / 60.25 | element 6 |
| 12 | -46.484 | 0.54 | air |  |
| 13 | -943.009 | 7.86 | 1.56873 / 63.16 | element 7 |
| 14 | -117.467 | 133.960006 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 133.98 | mm | 0.536 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 76 degrees for the lenses of this invention, not for
  this table alone.
