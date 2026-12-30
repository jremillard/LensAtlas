# Zoom lens, 8 elements, 25 to 12.3 mm, f/1.63

- lens: US4984876A/embodiment-1
- source: US4984876A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 12.3
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 25 to 12.3 mm at f/1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d17 |
|---|---|---|---|---|---|---|
| 1 | 25 | 1.63 | not given | 14.635 | 3 | 9.411816 |
| 2 | not given | 1.63 | not given | 8.649 | 13.476 | 9.411557 |
| 3 | 12.3 | 1.63 | not given | 1.5 | 19.631 | 9.411496 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.064 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 23.03 | 4.1 | 1.691 / 54.75 | element 2 |
| 3 | -199.877 | d3 | air |  |
| 4 | -51.773 | 1 | 1.6935 / 50.29 | element 3 |
| 5 | 8.957 | 3.2 | 1.80518 / 25.43 | element 4 |
| 6 | 16.871 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 14.1 | 3.1 | 1.713 / 53.93 | element 5 |
| 9 | -42.404 | 2.624 | air |  |
| 10 | -13.251 | 4.931 | 1.7552 / 27.51 | element 6 |
| 11 | 17.883 | 1.611 | air |  |
| 12 | 65.1 | 4.466 | 1.67 / 57.07 | element 7 |
| 13 | -14.473 | 0.1 | air |  |
| 14 | 18.071 | 4.001 | 1.67 / 57.07 | element 8 |
| 15 | -112.445 | 2 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.12 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 12.3 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent also prints a middle position, 8.649 and 13.476 for the spaces 3 and 6, but not its
  focal length. It is left out here.
