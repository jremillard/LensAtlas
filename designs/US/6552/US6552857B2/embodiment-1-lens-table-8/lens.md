# Lens with several focus positions, 8 elements, 126.15 to 125.39 mm, f/2.9

- lens: US6552857B2/embodiment-1-lens-table-8
- source: US6552857B2
- example: Embodiment 1 lens table 8, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 126.15 to 125.39
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 126.15 to 125.39 mm at f/2.9.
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
| 1 | 126.15 | 2.9 | not given | 20.13 | 2.53 | 58.978015 |
| 2 | 125.39 | 2.9 | not given | 2.95 | 4.62 | 74.063218 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.531 | 7.72 | 1.5924 / 68.3 | element 1 |
| 2 | 2457.373 | 0.1 | air |  |
| 3 | 60.091 | 5.95 | 1.5924 / 68.3 | element 2 |
| 4 | 165.043 | 2.99 | air |  |
| 5 | 698.849 | 3.2 | 1.63636 / 35.4 | element 3 |
| 6 | 64.917 | 22.84 | air |  |
| 7 | -51.602 | 1.9 | 1.54814 / 45.8 | element 4 |
| 8 | 67.739 | 4.5 | air |  |
| 9 | -69.838 | 3.04 | 1.7725 / 49.6 | element 5 |
| 10 | -49.943 | 0.1 | air |  |
| 11 | 71.916 | 8 | 1.618 / 63.4 | element 6 |
| 12 | -71.916 | d12 | air |  |
| 13 | -148.994 | 5.56 | 1.7725 / 49.6 | element 7 |
| 14 | -42.854 | d14 | air |  |
| 15 | -37.56 | 1.9 | 1.66672 / 48.3 | element 8 |
| 16 | -1024.286 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 126.15 | mm | 0.505 | printed | lens table of Embodiment 1 lens table 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59 | mm | 0.236 | printed | lens table of Embodiment 1 lens table 8 in text.md |
| f_2 | focal length | position 2 | 125.39 | mm | 0.502 | printed | lens table of Embodiment 1 lens table 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.09 | mm | 0.296 | printed | lens table of Embodiment 1 lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
