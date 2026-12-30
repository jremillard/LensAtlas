# Zoom lens, 11 elements, 67 to 194 mm

- lens: US4623226A/embodiment-4
- source: US4623226A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67 to 194
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system having three lens
groups". It has 11 elements with spherical surfaces only. The focal length is 67 to 194 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 67 | 4 | not given | 2.28 | 40.93 | 38.493193 |
| 2 | 114 | 4 | not given | 26.86 | 26.49 | 38.49408 |
| 3 | 194 | 4 | not given | 41.299 | 1.912 | 38.49428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.76 | 6.5 | 1.48749 / 70.2 | element 1 |
| 2 | -172.313 | 0.12 | air |  |
| 3 | 109.056 | 7.5 | 1.50048 / 66 | element 2 |
| 4 | -111.769 | 2 | 1.7495 / 35.3 | element 3 |
| 5 | 483.543 | d5 | air |  |
| 6 | -844.744 | 5 | 1.78472 / 25.7 | element 4 |
| 7 | -41.023 | 1.5 | 1.5263 / 51.2 | element 5 |
| 8 | 36.139 | 5.2 | air |  |
| 9 | -31.94 | 1.5 | 1.58904 / 53.2 | element 6 |
| 10 | 3814.64 | d10 | air |  |
| 11 | 52.326 | 5.5 | 1.61117 / 55.9 | element 7 |
| 12 | -37.502 | 2.4 | air |  |
| 13 | -32.724 | 2 | 1.78472 / 25.7 | element 8 |
| 14 | -110.328 | 0.37 | air |  |
| 15 | 47.639 | 4.98 | 1.5263 / 51.2 | element 9 |
| 16 | 154.948 | 53.84 | air |  |
| 17 | -20.709 | 2.21 | 1.757 / 47.9 | element 10 |
| 18 | -27.67 | 0.15 | air |  |
| 19 | 59.052 | 5.5 | 1.62374 / 47.1 | element 11 |
| 20 | -2279.574 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67 | mm | 0.268 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 114 | mm | 0.456 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed just before the third lens group.
