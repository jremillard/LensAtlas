# Lens with several focus positions, 9 elements, 85 to 84.51 mm, f/2.9

- lens: US6552857B2/embodiment-10-lens-table-12
- source: US6552857B2
- example: Embodiment 10 lens table 12, in text.md
- type: lens with several focus positions
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 85 to 84.51
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 9 elements with spherical surfaces only. The focal length is 85 to 84.51 mm at f/2.9. The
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
| 1 | 85 | 2.9 | not given | 8.39 | 2.13 | 38.988228 |
| 2 | 84.51 | 2.9 | not given | 1.39 | 3.21 | 44.919136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.703 | 4.74 | 1.6968 / 55.5 | element 1 |
| 2 | 129.933 | 0.07 | air |  |
| 3 | 38.602 | 4.24 | 1.6968 / 55.5 | element 2 |
| 4 | 66.211 | 2.75 | air |  |
| 5 | 79.762 | 1.4 | 1.6668 / 33 | element 3 |
| 6 | 29.374 | 12.38 | air |  |
| 7 | 23.999 | 4.1 | 1.56873 / 63.1 | element 4 |
| 8 | 144.343 | 2.31 | air |  |
| 9 | -112.419 | 1.2 | 1.60562 / 43.7 | element 5 |
| 10 | 25.214 | 7.4 | air |  |
| 11 | 137.993 | 1.2 | 1.80518 / 25.4 | element 6 |
| 12 | 41.27 | 0.37 | air |  |
| 13 | 39.718 | 5.7 | 1.834 / 37.2 | element 7 |
| 14 | -63.323 | d14 | air |  |
| 15 | -51.043 | 3.84 | 1.8061 / 40.9 | element 8 |
| 16 | -26.454 | d16 | air |  |
| 17 | -23.169 | 1.19 | 1.60717 / 40.3 | element 9 |
| 18 | -99.497 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 10 lens table 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 10 lens table 12 in text.md |
| f_2 | focal length | position 2 | 84.51 | mm | 0.338 | printed | lens table of Embodiment 10 lens table 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.92 | mm | 0.18 | printed | lens table of Embodiment 10 lens table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
