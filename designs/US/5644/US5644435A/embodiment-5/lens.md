# Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5

- lens: US5644435A/embodiment-5
- source: US5644435A
- example: Embodiment 5, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 117 to 187.2
- f_number: 4.5
- half_field_deg: 24.57 to 15.7
- magnification: -0.0315 to -0.05144
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 9 elements with spherical surfaces only. The focal length
is 117 to 187.2 mm at f/4.5, with a half field of 24.57 to 15.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d8 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 117 | 4.5 | 24.57 | 3719 | -0.0315 | 43.62 | 190.9507 |
| 2 | 152.1 | 4.5 | not given | 3717.7 | -0.04136 | 18.01 | 226.722 |
| 3 | 187.2 | 4.5 | 15.7 | 3716.4 | -0.05144 | 2 | 263.2209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.97432 | 3.8 | 1.806 / 40.7 | element 1 |
| 2 | 46.70251 | 6.68 | air |  |
| 3 | 75.47414 | 3.8 | 1.806 / 40.7 | element 2 |
| 4 | 64.1665 | 12.31 | air |  |
| 5 | -167.19973 | 3.8 | 1.713 / 53.9 | element 3 |
| 6 | 165.96583 | 0.3 | air |  |
| 7 | 81.10987 | 8 | 1.701215 / 29.44 | element 4 |
| 8 | -2448.18779 | d8 | air |  |
| 9 | 171.65234 | 6 | 1.713 / 53.9 | element 5 |
| 10 | -474.39115 | 0.3 | air |  |
| 11 | 79.41413 | 5 | 1.542414 / 64.82 | element 6 |
| 12 | 235.59711 | 21.32 | air |  |
| 13 | infinity | 4.92 | air | stop |
| 14 | -67.96841 | 3.8 | 1.795407 / 31.61 | element 7 |
| 15 | 128.02032 | 5.96 | air |  |
| 16 | -140.50475 | 7.1 | 1.713 / 53.9 | element 8 |
| 17 | -76.51524 | 0.3 | air |  |
| 18 | 268.32473 | 8 | 1.595464 / 61.63 | element 9 |
| 19 | -65.75338 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117 | mm | 0.468 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 152.1 | mm | 0.608 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 187.2 | mm | 0.749 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | distance of the image from the last surface of the table | position 1 | 190.8 | mm | 0.763 | printed | BFw in Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table starts at the screen. The patent prints the magnifications 31.75 and 19.44 from the
  panel to the screen; the object distances and the last thickness are calculated from them. The
  screen then stands still while the lens zooms. For the middle position the mean distance is used.
