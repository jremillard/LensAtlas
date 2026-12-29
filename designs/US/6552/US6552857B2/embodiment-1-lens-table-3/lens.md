# Lens with several focus positions, 8 elements, 127.13 to 126.79 mm, f/2.9

- lens: US6552857B2/embodiment-1-lens-table-3
- source: US6552857B2
- example: Embodiment 1 lens table 3, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 127.13 to 126.79
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 127.13 to 126.79 mm at f/2.9.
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
| 1 | 127.13 | 2.9 | not given | 14.42 | 4.31 | 59.523433 |
| 2 | 126.79 | 2.9 | not given | 1 | 6.58 | 70.689336 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.614 | 8 | 1.5924 / 68.3 | element 1 |
| 2 | 1851.497 | 0.1 | air |  |
| 3 | 52.05 | 8.36 | 1.5924 / 68.3 | element 2 |
| 4 | 257.017 | 1.86 | air |  |
| 5 | 539.121 | 2 | 1.63636 / 35.4 | element 3 |
| 6 | 60.628 | 18.22 | air |  |
| 7 | -65.698 | 3 | 1.54814 / 45.8 | element 4 |
| 8 | 63.348 | 6.26 | air |  |
| 9 | -76.996 | 3.51 | 1.7725 / 49.6 | element 5 |
| 10 | -54.154 | 0.1 | air |  |
| 11 | 77.321 | 10.08 | 1.618 / 63.4 | element 6 |
| 12 | -94.55 | d12 | air |  |
| 13 | -141.249 | 6.7 | 1.7725 / 49.6 | element 7 |
| 14 | -49.614 | d14 | air |  |
| 15 | -42.647 | 1.9 | 1.66672 / 48.3 | element 8 |
| 16 | -902.75 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 127.13 | mm | 0.509 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.53 | mm | 0.238 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 126.79 | mm | 0.507 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 70.67 | mm | 0.283 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
