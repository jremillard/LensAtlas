# Zoom projection lens, 8 elements, 117 to 187.2 mm, f/4.5

- lens: US5644435A/embodiment-3
- source: US5644435A
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 117 to 187.2
- f_number: 4.5
- half_field_deg: 24.58 to 15.7
- magnification: -0.0315 to -0.05147
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 8 elements with spherical surfaces only. The focal length
is 117 to 187.2 mm at f/4.5, with a half field of 24.58 to 15.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d6 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 117 | 4.5 | 24.58 | 3720.2 | -0.0315 | 47.01 | 190.9322 |
| 2 | 152.1 | 4.5 | not given | 3719.5 | -0.04138 | 19.31 | 225.9395 |
| 3 | 187.2 | 4.5 | 15.7 | 3718.7 | -0.05147 | 2 | 261.6741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.11306 | 3.8 | 1.834 / 37.35 | element 1 |
| 2 | 47.39013 | 19.01 | air |  |
| 3 | -169.12732 | 3.8 | 1.712999 / 53.94 | element 2 |
| 4 | 144.41371 | 0.3 | air |  |
| 5 | 84.27286 | 8 | 1.728251 / 28.32 | element 3 |
| 6 | -872.36087 | d6 | air |  |
| 7 | 182.6112 | 6 | 1.712999 / 53.94 | element 4 |
| 8 | -390.99953 | 0.3 | air |  |
| 9 | 82.28925 | 5 | 1.516798 / 64.2 | element 5 |
| 10 | 248.85672 | 20.64 | air |  |
| 11 | infinity | 5.01 | air | stop |
| 12 | -67.62239 | 3.8 | 1.717359 / 29.5 | element 6 |
| 13 | 133.51426 | 6.93 | air |  |
| 14 | -138.40205 | 7.1 | 1.712999 / 53.94 | element 7 |
| 15 | -76.74436 | 0.3 | air |  |
| 16 | 388.3588 | 8 | 1.563839 / 60.83 | element 8 |
| 17 | -67.77176 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117 | mm | 0.468 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 152.1 | mm | 0.608 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 187.2 | mm | 0.749 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | distance of the image from the last surface of the table | position 1 | 190.8 | mm | 0.763 | printed | BFw in Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table starts at the screen. The patent prints the magnifications 31.75 and 19.43 from the
  panel to the screen; the object distances and the last thickness are calculated from them. The
  screen then stands still while the lens zooms. For the middle position the mean distance is used.
