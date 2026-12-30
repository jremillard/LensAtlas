# Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.63

- lens: US5296968A/embodiment-3
- source: US5296968A
- example: Embodiment 3, in text.md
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
| 1 | 17.8 | 1.63 | not given | 10.688 | 2.8 | 0.606888 |
| 2 | not given | 1.63 | not given | 5.679 | 8.7 | 0.606899 |
| 3 | 9.2 | 1.63 | not given | 1 | 11.548 | 0.606954 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.466 | 1.3 | 1.84666 / 23.83 | element 1 |
| 2 | 18.584 | 1.2 | air |  |
| 3 | 22.04 | 4.6 | 1.7725 / 49.77 | element 2 |
| 4 | -203.157 | d4 | air |  |
| 5 | 440.748 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.122 | 1.7 | air |  |
| 7 | 8.415 | 2.4 | 1.84666 / 23.8 | element 4 |
| 8 | 9.922 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 9.298 | 3.2 | 1.7725 / 49.77 | element 5 |
| 11 | -44.119 | 2.2 | air |  |
| 12 | -10.315 | 3.4 | 1.84666 / 23.8 | element 6 |
| 13 | 11.873 | 0.8 | air |  |
| 14 | 91.68 | 3.5 | 1.7725 / 49.77 | element 7 |
| 15 | -10.432 | 0.1 | air |  |
| 16 | 10.076 | 3.6 | 1.7725 / 49.77 | element 8 |
| 17 | 36.475 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.12 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.8 | mm | 0.0712 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table has a third setting between the two, but the patent does not print its focal length. Its
  spaces are d4 = 5.679, d8 = 8.7 mm.
