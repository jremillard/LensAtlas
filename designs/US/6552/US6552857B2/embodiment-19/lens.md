# Zoom lens, 8 elements, 85 to 80.66 mm, f/2.9 to 3

- lens: US6552857B2/embodiment-19
- source: US6552857B2
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 85 to 80.66
- f_number: 2.9 to 3
- half_field_deg: 14.17 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Soft-focus lens system". It has 8 elements with
spherical surfaces only. The focal length is 85 to 80.66 mm at f/2.9 to 3, with a half field of
14.17 to 14.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 85 | 2.9 | 14.17 | 9.57 | 13.49 | 2.04 | 39.009636 |
| 2 | 84.63 | 2.9 | 14.29 | 9.57 | 1 | 3.64 | 49.886475 |
| 3 | 80.66 | 3 | 14.87 | 1.05 | 15.98 | 2.04 | 39.010531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.529 | 5.74 | 1.618 / 63.4 | element 1 |
| 2 | 1329.322 | 0.1 | air |  |
| 3 | 57.773 | 3.48 | 1.618 / 63.4 | element 2 |
| 4 | 146.924 | 4.07 | air |  |
| 5 | -152.867 | 1.4 | 1.7293 / 30.7 | element 3 |
| 6 | 69.999 | d6 | air |  |
| 7 | infinity | 2.16 | air | stop |
| 8 | -78.639 | 1.03 | 1.517 / 53.2 | element 4 |
| 9 | 34.758 | 3.12 | air |  |
| 10 | -61.613 | 3.83 | 1.7725 / 49.6 | element 5 |
| 11 | -43.623 | 0.1 | air |  |
| 12 | 43.469 | 6.04 | 1.5924 / 68.3 | element 6 |
| 13 | -65.513 | d13 | air |  |
| 14 | -123.985 | 4.93 | 1.7725 / 49.6 | element 7 |
| 15 | -31.37 | d15 | air |  |
| 16 | -27.441 | 1.17 | 1.66672 / 48.3 | element 8 |
| 17 | 804.045 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 19 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 84.63 | mm | 0.339 | printed | lens table of Embodiment 19 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.89 | mm | 0.2 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 80.66 | mm | 0.323 | printed | lens table of Embodiment 19 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39 | mm | 0.156 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 2.16 mm in front of surface 7 of the patent. It has its own row here,
  surface 7, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d6, is 2.16 mm shorter than printed.
