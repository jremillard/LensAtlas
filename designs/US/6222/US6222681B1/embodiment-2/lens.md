# Zoom lens, 9 elements, 4.8 to 13 mm, f/5

- lens: US6222681B1/embodiment-2
- source: US6222681B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 13
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta, Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 4.8 to 13 mm at f/5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 5 | not given | 1.491 | 9.341 | 4.506 | 1 | 5.536925 |
| 2 | 8.9 | 5 | not given | 6.776 | 4.056 | 2.696 | 2.81 | 5.536576 |
| 3 | 13 | 5 | not given | 9.429 | 1.403 | 1.544 | 3.961 | 5.536908 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.156 | 0.991 | 1.81263 / 25.46 | element 1 |
| 2 | 19.061 | 1.843 | air |  |
| 3 | 45.212 | 3.293 | 1.62555 / 58.12 | element 2 |
| 4 | -72.972 | 0.2 | air |  |
| 5 | 16.27 | 2.879 | 1.77621 / 49.62 | element 3 |
| 6 | 48.45 | d6 | air |  |
| 7 | 33.344 | 0.711 | 1.8393 / 37.34 | element 4 |
| 8 | 4.743 | 2.339 | air |  |
| 9 | -12.099 | 0.722 | 1.71615 / 53.94 | element 5 |
| 10 | 9.023 | 2.49 | 1.85505 / 23.78 | element 6 |
| 11 | -37.107 | d11 | air |  |
| 12 | infinity | 1.68 | air | stop |
| 13 | 22.381 | 2.118 | 1.71615 / 53.94 | element 7 |
| 14 | -20.903 | d14 | air |  |
| 15 | 11.707 | 1.099 | 1.85505 / 23.78 | element 8 |
| 16 | 4.936 | 3.646 | 1.62555 / 58.12 | element 9 |
| 17 | -15.735 | d17 | air |  |
| 18 | infinity | 4.21 | 1.51872 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the aperture is in the third group, in front of the seventh lens.
- Index: the patent says that the index is at the d line, but all 7 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
