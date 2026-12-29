# Zoom lens, 12 elements, 9.201 to 43.729 mm, f/1.8

- lens: US4113355A/lens-table-1
- source: US4113355A
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.201 to 43.729
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Macro zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 9.201 to 43.729 mm at f/1.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 9.2013617 | 1.8 | not given | 1.3779 | 22.6494 | 16.6646 | 9.371288 |
| 2 | 20.058969 | 1.8 | not given | 15.5379 | 16.154 | 9 | 9.371288 |
| 3 | 43.728529 | 1.8 | not given | 22.0333 | 1.994 | 16.6646 | 9.371308 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.11 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 39.46 | 7.3 | 1.58913 / 61.1 | element 2 |
| 3 | -112.5 | 0.1 | air |  |
| 4 | 30.84 | 4.5 | 1.58913 / 61.1 | element 3 |
| 5 | 109.18112 | d5 | air |  |
| 6 | 304.2 | 0.9 | 1.62299 / 58.2 | element 4 |
| 7 | 13.14 | 2.7 | air |  |
| 8 | -18.72 | 0.9 | 1.6935 / 53.3 | element 5 |
| 9 | 14.88 | 2.5 | 1.80518 / 25.4 | element 6 |
| 10 | 195.66025 | d10 | air |  |
| 11 | 74.09 | 1.7 | 1.58913 / 61.1 | element 7 |
| 12 | -39.75386 | d12 | air |  |
| 13 | 13.2 | 3.3 | 1.6935 / 53.3 | element 8 |
| 14 | 88.5 | 1.5 | air |  |
| 15 | -20 | 4.9 | 1.80518 / 25.4 | element 9 |
| 16 | 33 | 3.7 | air |  |
| 17 | 480 | 3.2 | 1.6935 / 53.3 | element 10 |
| 18 | -19.1 | 0.1 | air |  |
| 19 | 18.4 | 3.2 | 1.6935 / 53.3 | element 11 |
| 20 | -38.6 | 3.3 | air |  |
| 21 | -13.9 | 0.8 | 1.78472 / 25.7 | element 12 |
| 22 | -33.89101 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2013617 | mm | 0.0368 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 20.058969 | mm | 0.0802 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 43.728529 | mm | 0.175 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
