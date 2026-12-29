# Lens with several focus positions, 8 elements, 120 to 119.39 mm, f/2.8

- lens: US6552857B2/embodiment-1-lens-table-5
- source: US6552857B2
- example: Embodiment 1 lens table 5, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 120 to 119.39
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 120 to 119.39 mm at f/2.8. The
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
| 1 | 120 | 2.8 | not given | 12.75 | 4.52 | 57.51385 |
| 2 | 119.39 | 2.8 | not given | 1 | 7.7 | 66.050367 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.654 | 7.07 | 1.48497 / 70.2 | element 1 |
| 2 | 263.545 | 0.1 | air |  |
| 3 | 63.484 | 8.5 | 1.5924 / 68.3 | element 2 |
| 4 | -235.927 | 2.86 | air |  |
| 5 | -131.03 | 2 | 1.62247 / 36.1 | element 3 |
| 6 | 80.351 | 15.19 | air |  |
| 7 | -50.758 | 2 | 1.53077 / 48.3 | element 4 |
| 8 | 92.864 | 4.38 | air |  |
| 9 | -77.452 | 4.7 | 1.56907 / 71.3 | element 5 |
| 10 | -39.789 | 0.1 | air |  |
| 11 | 88.387 | 7.72 | 1.7725 / 49.6 | element 6 |
| 12 | -136.937 | d12 | air |  |
| 13 | -164.836 | 7.86 | 1.58144 / 40.7 | element 7 |
| 14 | -44.945 | d14 | air |  |
| 15 | -39.356 | 2 | 1.65016 / 39.4 | element 8 |
| 16 | 1734.7 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 120 | mm | 0.48 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.09 | mm | 0.228 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| f_2 | focal length | position 2 | 119.39 | mm | 0.478 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.63 | mm | 0.263 | printed | lens table of Embodiment 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 57.5139),
  `bf_2` (calculated 66.0504). The patent means something else, or the number was misread.
