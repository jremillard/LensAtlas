# Lens with several focus positions, 8 elements, 128.77 to 127.97 mm, f/2.8

- lens: US6552857B2/embodiment-10
- source: US6552857B2
- example: Embodiment 10, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 128.77 to 127.97
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 128.77 to 127.97 mm at f/2.8.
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
| 1 | 128.77 | 2.8 | not given | 21.45 | 2.45 | 58.929639 |
| 2 | 127.97 | 2.8 | not given | 4.13 | 4.51 | 74.195543 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.476 | 7.87 | 1.5924 / 68.3 | element 1 |
| 2 | 4220.69 | 0.1 | air |  |
| 3 | 60.165 | 7.09 | 1.5924 / 68.3 | element 2 |
| 4 | 185.748 | 3.01 | air |  |
| 5 | 748.715 | 3.69 | 1.63636 / 35.4 | element 3 |
| 6 | 66.377 | 23.3 | air |  |
| 7 | -53.236 | 1.92 | 1.54814 / 45.8 | element 4 |
| 8 | 66.111 | 4.64 | air |  |
| 9 | -71.475 | 2.92 | 1.7725 / 49.6 | element 5 |
| 10 | -51.87 | 0.1 | air |  |
| 11 | 72.466 | 8 | 1.618 / 63.4 | element 6 |
| 12 | -70.418 | d12 | air |  |
| 13 | -142.507 | 5.75 | 1.7725 / 49.6 | element 7 |
| 14 | -42.693 | d14 | air |  |
| 15 | -37.631 | 1.9 | 1.66672 / 48.3 | element 8 |
| 16 | -656.041 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 128.77 | mm | 0.515 | printed | lens table of Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.01 | mm | 0.236 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 127.97 | mm | 0.512 | printed | lens table of Embodiment 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.27 | mm | 0.297 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
