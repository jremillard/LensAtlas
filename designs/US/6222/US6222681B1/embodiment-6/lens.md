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
- f_number: 4.8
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
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 4.8 | not given | 1.487 | 9.339 | 4.497 | 1.009 | 5.416852 |
| 2 | 8.9 | 4.8 | not given | 6.919 | 3.906 | 2.545 | 2.961 | 5.398686 |
| 3 | 13 | 4.8 | not given | 9.618 | 1.207 | 1.268 | 4.238 | 5.400353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.817 | 0.984 | 1.81263 / 25.46 | element 1 |
| 2 | 18.976 | 1.837 | air |  |
| 3 | 45.334 | 3.287 | 1.62555 / 58.12 | element 2 |
| 4 | -72.027 | 0.2 | air |  |
| 5 | 16.246 | 2.875 | 1.77621 / 49.62 | element 3 |
| 6 | 44.61 | d6 | air |  |
| 7 | 29.41 | 0.709 | 1.8393 / 37.34 | element 4 |
| 8 | 4.787 | 2.332 | air |  |
| 9 | -11.969 | 0.714 | 1.71615 / 53.94 | element 5 |
| 10 | 8.904 | 2.48 | 1.85505 / 23.78 | element 6 |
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
| f_1 | focal length | position 1 | 4.8 | mm | 0.035 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.048 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprints corrected: the radius of surface 6 is printed as 49.610 and taken as 44.61, and the
  middle value of d17 is printed as 2.545 (the value of d14 again) and taken as 2.961. The other two
  positions and the other embodiments show that d14 + d17 stays the same (5.506). With both changes
  the focal lengths are 4.832, 8.855 and 13.001, as in the other embodiments, and the image stays in
  place. The change of the radius is likely, not proven.
- F-number: the patent prints 4.8 without a position; it is used for all three.
- Index: the patent says that the index is at the d line, but its glasses are known glasses that
  have this index at the e line (546.1 nm), and none fits the d line. For example, 1.81263 / 25.46
  is the glass with 1.80518 at the d line. So the line named in the patent is probably wrong. The
  file keeps the d line, as the patent says.
