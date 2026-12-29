# Lens with several focus positions, 8 elements, 85 to 84.38 mm, f/2.9

- lens: US6552857B2/embodiment-1
- source: US6552857B2
- example: Embodiment 1, in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 85 to 84.38
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements with spherical surfaces only. The focal length is 85 to 84.38 mm at f/2.9. The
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
| 1 | 85 | 2.9 | not given | 13.55 | 2.99 | 40.267756 |
| 2 | 84.38 | 2.9 | not given | 4.97 | 5.44 | 46.393785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.183 | 5.49 | 1.5924 / 68.3 | element 1 |
| 2 | 159.905 | 0.1 | air |  |
| 3 | 39.991 | 4.01 | 1.5924 / 68.3 | element 2 |
| 4 | 128.469 | 0.84 | air |  |
| 5 | 464.265 | 1.5 | 1.63636 / 35.4 | element 3 |
| 6 | 48.223 | 10.52 | air |  |
| 7 | -42.737 | 1.57 | 1.54814 / 45.8 | element 4 |
| 8 | 40 | 3.47 | air |  |
| 9 | -62.096 | 2.27 | 1.7725 / 49.6 | element 5 |
| 10 | -41.822 | 0.1 | air |  |
| 11 | 45.031 | 7 | 1.618 / 63.4 | element 6 |
| 12 | -51.971 | d12 | air |  |
| 13 | -57.503 | 3.55 | 1.7725 / 49.6 | element 7 |
| 14 | -30.612 | d14 | air |  |
| 15 | -25.303 | 1.5 | 1.66672 / 48.3 | element 8 |
| 16 | -128.427 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.3 | mm | 0.161 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 84.38 | mm | 0.338 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.43 | mm | 0.186 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
