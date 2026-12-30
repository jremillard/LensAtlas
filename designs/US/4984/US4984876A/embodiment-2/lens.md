# Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.63

- lens: US4984876A/embodiment-2
- source: US4984876A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.8 to 9.2
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 17.8 to 9.2 mm at f/1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 17.8 | 1.63 | not given | 10.929 | 2.8 | 0.524146 |
| 2 | not given | 1.63 | not given | 6.054 | 8.862 | 0.519648 |
| 3 | 9.2 | 1.63 | not given | 1.5 | 11.788 | 0.517919 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.571 | 1.3 | 1.80518 / 25.43 | element 1 |
| 2 | 18.51 | 1.2 | air |  |
| 3 | 21.945 | 4.6 | 1.7725 / 49.77 | element 2 |
| 4 | -131.591 | d4 | air |  |
| 5 | -398.359 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.312 | 1.7 | air |  |
| 7 | 8.645 | 2.4 | 1.80518 / 25.43 | element 4 |
| 8 | 10.669 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 9.525 | 3.2 | 1.7725 / 49.77 | element 5 |
| 11 | -44.793 | 2.2 | air |  |
| 12 | -10.396 | 3.4 | 1.80518 / 25.43 | element 6 |
| 13 | 11.678 | 0.8 | air |  |
| 14 | 83.678 | 3.5 | 1.7725 / 49.77 | element 7 |
| 15 | -10.533 | 0.1 | air |  |
| 16 | 9.889 | 3.6 | 1.7725 / 49.77 | element 8 |
| 17 | 28.07 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.12 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.8 | mm | 0.0712 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent also prints a middle position, 6.054 and 8.862 for the spaces 4 and 8, but not its
  focal length. It is left out here.
