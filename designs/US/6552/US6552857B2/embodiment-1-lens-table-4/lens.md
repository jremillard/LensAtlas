# Lens with several focus positions, 8 elements, 85 to 84.78 mm, f/2.9

- lens: US6552857B2/embodiment-1-lens-table-4
- source: US6552857B2
- example: Embodiment 1 lens table 4, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 85 to 84.78
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 85 to 84.78 mm at f/2.9. The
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

| position | focal length | F-number | half field (deg) | d12 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 85 | 2.9 | not given | 5.98 | 4.98 | 39.97842 |
| 2 | 84.78 | 2.9 | not given | 1.04 | 6.74 | 43.167838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.478 | 5 | 1.5924 / 68.3 | element 1 |
| 2 | 164.267 | 0.1 | air |  |
| 3 | 36.618 | 5.11 | 1.5924 / 68.3 | element 2 |
| 4 | 665.712 | 0.8 | air |  |
| 5 | 174.296 | 1.5 | 1.6668 / 33 | element 3 |
| 6 | 54.801 | 5.45 | air |  |
| 7 | -52.405 | 1.2 | 1.57501 / 41.5 | element 4 |
| 8 | 32.552 | 8.57 | air |  |
| 9 | -48.596 | 3.12 | 1.72916 / 54.7 | element 5 |
| 10 | -34.699 | 1 | air |  |
| 11 | 55.943 | 5.8 | 1.618 / 63.4 | element 6 |
| 12 | -79.969 | d12 | air |  |
| 13 | -71.42 | 4.5 | 1.65016 / 39.4 | element 7 |
| 14 | -33.466 | d14 | air |  |
| 15 | -29.218 | 1.5 | 1.7859 / 44.2 | element 8 |
| 16 | -167.924 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.97 | mm | 0.16 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_2 | focal length | position 2 | 84.78 | mm | 0.339 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.15 | mm | 0.173 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
