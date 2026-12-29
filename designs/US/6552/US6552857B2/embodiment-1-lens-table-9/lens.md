# Lens with several focus positions, 8 elements, 124.68 to 124.06 mm, f/2.9

- lens: US6552857B2/embodiment-1-lens-table-9
- source: US6552857B2
- example: Embodiment 1 lens table 9, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 124.68 to 124.06
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 124.68 to 124.06 mm at f/2.9.
The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 124.68 | 2.9 | not given | 20.59 | 2.75 | 59.079866 |
| 2 | 124.06 | 2.9 | not given | 4.08 | 4.74 | 73.592999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.489 | 7.56 | 1.618 / 63.4 | element 1 |
| 2 | -1254.882 | 0.1 | air |  |
| 3 | 63.947 | 6.04 | 1.618 / 63.4 | element 2 |
| 4 | 152.749 | 2.51 | air |  |
| 5 | 1529.856 | 3 | 1.6668 / 33 | element 3 |
| 6 | 74.987 | 23.89 | air |  |
| 7 | -46.52 | 1.9 | 1.53172 / 48.9 | element 4 |
| 8 | 69.625 | 4.51 | air |  |
| 9 | -71.118 | 3.19 | 1.6968 / 55.5 | element 5 |
| 10 | -47.415 | 0.1 | air |  |
| 11 | 72.842 | 7.84 | 1.5924 / 68.3 | element 6 |
| 12 | -64.805 | d12 | air |  |
| 13 | -176.857 | 5.89 | 1.7725 / 49.6 | element 7 |
| 14 | -43.848 | d14 | air |  |
| 15 | -37.951 | 1.9 | 1.66672 / 48.3 | element 8 |
| 16 | 2809.636 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 124.68 | mm | 0.499 | printed | lens table of Embodiment 1 lens table 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.09 | mm | 0.236 | printed | lens table of Embodiment 1 lens table 9 in text.md |
| f_2 | focal length | position 2 | 124.06 | mm | 0.496 | printed | lens table of Embodiment 1 lens table 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.61 | mm | 0.294 | printed | lens table of Embodiment 1 lens table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
