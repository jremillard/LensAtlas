# Lens with several focus positions, 8 elements, 85 to 85.11 mm, f/2.9

- lens: US6552857B2/embodiment-1-lens-table-2
- source: US6552857B2
- example: Embodiment 1 lens table 2, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 85 to 85.11
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 85 to 85.11 mm at f/2.9. The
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
| 1 | 85 | 2.9 | not given | 12.46 | 3.38 | 39.415903 |
| 2 | 85.11 | 2.9 | not given | 1 | 5.34 | 48.91408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.256 | 5.97 | 1.5924 / 68.3 | element 1 |
| 2 | 495.714 | 0.1 | air |  |
| 3 | 51.395 | 4.64 | 1.5924 / 68.3 | element 2 |
| 4 | 745.851 | 2.92 | air |  |
| 5 | -202.047 | 1.53 | 1.6668 / 33 | element 3 |
| 6 | 73.641 | 5.02 | air |  |
| 7 | -52.751 | 1.2 | 1.54814 / 45.8 | element 4 |
| 8 | 43.498 | 8.83 | air |  |
| 9 | -62.61 | 2.79 | 1.72916 / 54.7 | element 5 |
| 10 | -38.877 | 0.39 | air |  |
| 11 | 63.141 | 6.34 | 1.618 / 63.4 | element 6 |
| 12 | -78.249 | d12 | air |  |
| 13 | -203.119 | 4.6 | 1.7725 / 49.6 | element 7 |
| 14 | -38.627 | d14 | air |  |
| 15 | -32.341 | 1.5 | 1.7859 / 44.2 | element 8 |
| 16 | 742.357 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.41 | mm | 0.158 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 85.11 | mm | 0.34 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.9 | mm | 0.196 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
