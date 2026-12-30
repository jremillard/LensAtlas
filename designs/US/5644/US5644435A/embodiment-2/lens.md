# Zoom projection lens, 8 elements, 117 to 175.5 mm, f/4.5

- lens: US5644435A/embodiment-2
- source: US5644435A
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 117 to 175.5
- f_number: 4.5
- half_field_deg: 24.45 to 16.64
- magnification: -0.0315 to -0.04808
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 8 elements with spherical surfaces only. The focal length
is 117 to 175.5 mm at f/4.5, with a half field of 24.45 to 16.64 degrees. The table gives 3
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
| 1 | 117 | 4.5 | 24.45 | 3721.1 | -0.0315 | 43.04 | 190.1465 |
| 2 | 146.3 | 4.5 | not given | 3720.7 | -0.03972 | 18.29 | 219.1015 |
| 3 | 175.5 | 4.5 | 16.64 | 3720.4 | -0.04808 | 1.8 | 248.5435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.44523 | 3.8 | 1.834 / 37.35 | element 1 |
| 2 | 48.76589 | 15.5 | air |  |
| 3 | -386.84997 | 3.8 | 1.712999 / 53.94 | element 2 |
| 4 | 111.07785 | 3.59 | air |  |
| 5 | 79.1798 | 8 | 1.728251 / 28.32 | element 3 |
| 6 | 914.40918 | d6 | air |  |
| 7 | infinity | 6 | 1.712999 / 53.94 | element 4 |
| 8 | -150.26591 | 0.3 | air |  |
| 9 | 82.5005 | 5 | 1.516798 / 64.2 | element 5 |
| 10 | 320.65297 | 24.27 | air |  |
| 11 | infinity | 5.49 | air | stop |
| 12 | -55.15337 | 5.5 | 1.717359 / 29.5 | element 6 |
| 13 | 259.9815 | 7.41 | air |  |
| 14 | -146.49466 | 5 | 1.712999 / 53.94 | element 7 |
| 15 | -63.88569 | 0.3 | air |  |
| 16 | -977.80369 | 8 | 1.563839 / 60.83 | element 8 |
| 17 | -65.8604 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117 | mm | 0.468 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 146.3 | mm | 0.585 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 175.5 | mm | 0.702 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | distance of the image from the last surface of the table | position 1 | 190 | mm | 0.76 | printed | BFw in Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table starts at the screen. The patent prints the magnifications 31.75 and 20.8 from the panel
  to the screen; the object distances and the last thickness are calculated from them. The screen
  then stands still while the lens zooms. For the middle position the mean distance is used.
