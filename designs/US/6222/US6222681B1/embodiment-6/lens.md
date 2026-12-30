# Zoom lens, 9 elements, 4.8 to 13 mm

- lens: US6222681B1/embodiment-6
- source: US6222681B1
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 13
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta, Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 4.8 to 13 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | not given | not given | 1.487 | 9.339 | 4.497 | 1.009 | 5.255535 |
| 2 | 8.9 | not given | not given | 6.919 | 3.906 | 2.545 | 2.545 | 5.47175 |
| 3 | 13 | not given | not given | 9.618 | 1.207 | 1.268 | 4.238 | 4.825938 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.817 | 0.984 | 1.81263 / 25.46 | element 1 |
| 2 | 18.976 | 1.837 | air |  |
| 3 | 45.334 | 3.287 | 1.62555 / 58.12 | element 2 |
| 4 | -72.027 | 0.2 | air |  |
| 5 | 16.246 | 2.875 | 1.77621 / 49.62 | element 3 |
| 6 | 49.61 | d6 | air |  |
| 7 | 29.41 | 0.709 | 1.8393 / 37.34 | element 4 |
| 8 | 4.787 | 2.332 | air |  |
| 9 | -11.969 | 0.714 | 1.71615 / 53.94 | element 5 |
| 10 | 8.904 | 2.98 | 1.85505 / 23.78 | element 6 |
| 11 | -39.023 | d11 | air |  |
| 12 | infinity | 1.68 | air | stop |
| 13 | 22.123 | 2.117 | 1.71615 / 53.94 | element 7 |
| 14 | -20.195 | d14 | air |  |
| 15 | 11.861 | 1.1 | 1.85505 / 23.78 | element 8 |
| 16 | 4.902 | 3.642 | 1.62555 / 58.12 | element 9 |
| 17 | -15.591 | d17 | air |  |
| 18 | infinity | 4.21 | 1.51872 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the thickness of surface 10 is printed as 2.48 and taken as 2.98. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
