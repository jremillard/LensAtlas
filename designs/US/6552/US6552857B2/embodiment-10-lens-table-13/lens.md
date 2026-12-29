# Lens with several focus positions, 9 elements, 87.65 to 86.75 mm, f/2.9

- lens: US6552857B2/embodiment-10-lens-table-13
- source: US6552857B2
- example: Embodiment 10 lens table 13, in text.md
- type: lens with several focus positions
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 87.65 to 86.75
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 9 elements with spherical surfaces only. The focal length is 87.65 to 86.75 mm at f/2.9. The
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

| position | focal length | F-number | half field (deg) | d14 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 87.65 | 2.9 | not given | 17.53 | 1.85 | 38.972854 |
| 2 | 86.75 | 2.9 | not given | 3.91 | 3.61 | 50.832171 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.893 | 4.62 | 1.6968 / 55.5 | element 1 |
| 2 | 110.989 | 0.07 | air |  |
| 3 | 36.603 | 4.35 | 1.5924 / 68.3 | element 2 |
| 4 | 58.274 | 3 | air |  |
| 5 | 86.662 | 1.67 | 1.59551 / 39.2 | element 3 |
| 6 | 28.765 | 11.82 | air |  |
| 7 | 35.853 | 3.1 | 1.618 / 63.4 | element 4 |
| 8 | 167.053 | 3.06 | air |  |
| 9 | -51.623 | 3 | 1.6398 / 34.5 | element 5 |
| 10 | 37.308 | 2.57 | air |  |
| 11 | 186.745 | 1.2 | 1.80518 / 25.4 | element 6 |
| 12 | 61.78 | 0.23 | air |  |
| 13 | 47.808 | 5.73 | 1.834 / 37.2 | element 7 |
| 14 | -46.245 | d14 | air |  |
| 15 | -41.659 | 3.5 | 1.8061 / 40.9 | element 8 |
| 16 | -25.136 | d16 | air |  |
| 17 | -22.662 | 1.19 | 1.60717 / 40.3 | element 9 |
| 18 | -60.021 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 87.65 | mm | 0.351 | printed | lens table of Embodiment 10 lens table 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.99 | mm | 0.156 | printed | lens table of Embodiment 10 lens table 13 in text.md |
| f_2 | focal length | position 2 | 86.75 | mm | 0.347 | printed | lens table of Embodiment 10 lens table 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.85 | mm | 0.203 | printed | lens table of Embodiment 10 lens table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
