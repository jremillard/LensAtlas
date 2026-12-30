# Zoom lens, 15 elements, 86.5 to 250 mm, f/5

- lens: US4025167A/embodiment-1
- source: US4025167A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 86.5 to 250
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto-type zoom lens system". It has
15 elements with spherical surfaces only. The focal length is 86.5 to 250 mm at f/5. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 86.5 | 5 | not given | 1.74 | 44.22 | 14.46 | 58.465841 |
| 2 | 151.4 | 5 | not given | 31.76 | 27.07 | 1.59 | 58.461413 |
| 3 | 250 | 5 | not given | 47.53 | 1.03 | 11.86 | 58.456717 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.961 | 6.25 | 1.48749 / 70.2 | element 1 |
| 2 | -306.308 | 0.58 | air |  |
| 3 | 122.382 | 5.78 | 1.62299 / 58.1 | element 2 |
| 4 | -221.461 | 2.4 | 1.78472 / 25.7 | element 3 |
| 5 | 504.707 | d5 | air |  |
| 6 | -738.315 | 1.7 | 1.56873 / 63.2 | element 4 |
| 7 | 75.815 | 1.5 | air |  |
| 8 | 718.424 | 4 | 1.7618 / 27.1 | element 5 |
| 9 | -52.778 | 1.5 | 1.62299 / 58.1 | element 6 |
| 10 | 67.332 | 4.5 | air |  |
| 11 | -46.001 | 1.7 | 1.56384 / 60.8 | element 7 |
| 12 | -253.441 | d12 | air |  |
| 13 | 177.012 | 5.5 | 1.618 / 63.4 | element 8 |
| 14 | -35.277 | 1.5 | 1.72342 / 38 | element 9 |
| 15 | -87.628 | d15 | air |  |
| 16 | 39.044 | 5.67 | 1.49831 / 65 | element 10 |
| 17 | -1006.691 | 0.6 | air |  |
| 18 | 32.847 | 8.61 | 1.54739 / 53.6 | element 11 |
| 19 | -115.909 | 0.91 | air |  |
| 20 | -107.102 | 2.52 | 1.8061 / 40.9 | element 12 |
| 21 | 26.393 | 39 | air |  |
| 22 | 101.736 | 7.17 | 1.59551 / 39.2 | element 13 |
| 23 | -38.824 | 1.5 | air |  |
| 24 | -36.459 | 2 | 1.72 / 43.7 | element 14 |
| 25 | 68.595 | 3.5 | air |  |
| 26 | 72.873 | 5.61 | 1.55671 / 58.6 | element 15 |
| 27 | -115.433 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 86.5 | mm | 0.346 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 151.4 | mm | 0.606 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 250 | mm | 1 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 20 is printed as 107.102 and taken as -107.102. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
