# Zoom lens, 7 elements, 36 to 68.5 mm

- lens: US4452512A/embodiment-6
- source: US4452512A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68.5
- f_number: not given
- half_field_deg: 31 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 36 to 68.5 mm, with a half field of 31 to
17.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 36 | not given | 31 | 35.706 | 46.616917 |
| 2 | 68.5 | not given | 17.5 | 0.052 | 68.7681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.226 | 2.1 | 1.6228 / 57.1 | element 1 |
| 2 | 22.7022 | 7.878 | air |  |
| 3 | -456.3736 | 2 | 1.6228 / 57.1 | element 2 |
| 4 | 40.3657 | 3.944 | air |  |
| 5 | 35.5408 | 4.17 | 1.72342 / 38 | element 3 |
| 6 | 104.6907 | d6 | air |  |
| 7 | 52.7644 | 6.343 | 1.6583 / 57.3 | element 4 |
| 8 | -102.0611 | 2.009 | air |  |
| 9 | 26.2833 | 3.63 | 1.6583 / 57.3 | element 5 |
| 10 | 107.5007 | 3.93 | air |  |
| 11 | -73.0658 | 6.64 | 1.80518 / 25.4 | element 6 |
| 12 | 25.2538 | 3.394 | air |  |
| 13 | 318.6274 | 3.282 | 1.64769 / 33.8 | element 7 |
| 14 | -28.9424 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 68.5 | mm | 0.274 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives full angles of 62 to 35 degrees for the zoom range of the lenses of this
  invention, not for this table alone.
