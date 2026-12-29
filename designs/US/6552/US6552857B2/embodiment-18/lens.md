# Zoom lens, 8 elements, 85 to 80.54 mm, f/2.9 to 3

- lens: US6552857B2/embodiment-18
- source: US6552857B2
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 85 to 80.54
- f_number: 2.9 to 3
- half_field_deg: 14.1 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Soft-focus lens system". It has 8 elements with
spherical surfaces only. The focal length is 85 to 80.54 mm at f/2.9 to 3, with a half field of 14.1
to 14.87 degrees. The table gives 3 positions.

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
| 1 | 85 | 2.9 | 14.1 | 11.61 | 14.09 | 2.1 | 38.981687 |
| 2 | 84.64 | 2.9 | 14.22 | 11.61 | 1 | 3.78 | 50.408879 |
| 3 | 80.54 | 3 | 14.87 | 2.89 | 16.8 | 2.1 | 38.975048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.341 | 6 | 1.618 / 63.4 | element 1 |
| 2 | -2681.074 | 0.07 | air |  |
| 3 | 43.585 | 4.18 | 1.618 / 63.4 | element 2 |
| 4 | 125.938 | 3.07 | air |  |
| 5 | -1567.212 | 1.4 | 1.67722 / 31.6 | element 3 |
| 6 | 50.625 | d6 | air |  |
| 7 | infinity | 3.18 | air | stop |
| 8 | -33.811 | 1.03 | 1.54141 / 50.9 | element 4 |
| 9 | 46.885 | 2.75 | air |  |
| 10 | -62.036 | 2.06 | 1.7725 / 49.6 | element 5 |
| 11 | -37.69 | 0.07 | air |  |
| 12 | 51.724 | 6.26 | 1.5924 / 68.3 | element 6 |
| 13 | -42.63 | d13 | air |  |
| 14 | -120.794 | 4.89 | 1.7725 / 49.6 | element 7 |
| 15 | -31.503 | d15 | air |  |
| 16 | -27.51 | 1.17 | 1.66672 / 48.3 | element 8 |
| 17 | 1066.2 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 18 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 84.64 | mm | 0.339 | printed | lens table of Embodiment 18 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.41 | mm | 0.202 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 80.54 | mm | 0.322 | printed | lens table of Embodiment 18 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39 | mm | 0.156 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 3.18 mm in front of surface 7 of the patent. It has its own row here,
  surface 7, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d6, is 3.18 mm shorter than printed.
