# Camera lens, 7 elements, 100 mm

- lens: US3992086A/embodiment-1
- source: US3992086A
- example: Embodiment 1, in text.md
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
| 1 | 87.306 | 14.28 | 1.72 / 42.08 | element 1 |
| 2 | 162.911 | 0.357 | air |  |
| 3 | 97.551 | 5.356 | 1.58913 / 61.11 | element 2 |
| 4 | 36.31 | 14.6 | air |  |
| 5 | 114.111 | 5.356 | 1.58913 / 61.11 | element 3 |
| 6 | 39.524 | 11.283 | air |  |
| 7 | 78.687 | 48.775 | 1.6779 / 53.36 | element 4 |
| 8 | -73.327 | 7.141 | air |  |
| 9 | -76.694 | 10.926 | 1.7618 / 27.11 | element 5 |
| 10 | 230.504 | 4.606 | air |  |
| 11 | -143.783 | 8.927 | 1.6968 / 55.62 | element 6 |
| 12 | -50.05 | 0.536 | air |  |
| 13 | -1724.112 | 7.855 | 1.56873 / 63.16 | element 7 |
| 14 | -113.904 | 134.050754 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 134.05 | mm | 0.536 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 76 degrees for the lenses of this invention, not for
  this table alone.
