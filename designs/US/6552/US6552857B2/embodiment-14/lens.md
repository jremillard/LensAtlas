# Lens with several focus positions, 10 elements, 85.72 to 85.17 mm, f/2.9

- lens: US6552857B2/embodiment-14
- source: US6552857B2
- example: Embodiment 14, in text.md
- type: lens with several focus positions
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 85.72 to 85.17
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 10 elements with spherical surfaces only. The focal length is 85.72 to 85.17 mm at f/2.9. The
table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d16 | d18 | d20 |
|---|---|---|---|---|---|---|
| 1 | 85.72 | 2.9 | not given | 10.21 | 3.57 | 39.004016 |
| 2 | 85.17 | 2.9 | not given | 1.93 | 5.99 | 44.858007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.997 | 4.74 | 1.72 / 50.2 | element 1 |
| 2 | 126.624 | 0.07 | air |  |
| 3 | 40.877 | 3.14 | 1.58913 / 61.2 | element 2 |
| 4 | 48.432 | 3 | air |  |
| 5 | 116.935 | 2.63 | 1.69895 / 30.1 | element 3 |
| 6 | 38.936 | 8.03 | air |  |
| 7 | 33.504 | 2.63 | 1.48749 / 70.2 | element 4 |
| 8 | 75.692 | 0.1 | air |  |
| 9 | 30.387 | 3.08 | 1.58913 / 61.2 | element 5 |
| 10 | 131.641 | 2.62 | air |  |
| 11 | -96.739 | 1.2 | 1.58267 / 46.6 | element 6 |
| 12 | 26.104 | 6.72 | air |  |
| 13 | 181.133 | 1.2 | 1.80518 / 25.4 | element 7 |
| 14 | 42.719 | 0.43 | air |  |
| 15 | 42.095 | 6.43 | 1.834 / 37.2 | element 8 |
| 16 | -55.486 | d16 | air |  |
| 17 | -37.977 | 3.19 | 1.8061 / 40.9 | element 9 |
| 18 | -26.029 | d18 | air |  |
| 19 | -23.511 | 1.19 | 1.60717 / 40.3 | element 10 |
| 20 | -75.295 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85.72 | mm | 0.343 | printed | lens table of Embodiment 14 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 85.17 | mm | 0.341 | printed | lens table of Embodiment 14 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.87 | mm | 0.179 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
