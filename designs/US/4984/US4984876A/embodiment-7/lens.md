# Zoom lens, 8 elements, 19.7 to 10.2 mm, f/1.44

- lens: US4984876A/embodiment-7
- source: US4984876A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.7 to 10.2
- f_number: 1.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 19.7 to 10.2 mm at f/1.44. The table gives 3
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
| 1 | 19.7 | 1.44 | not given | 11.414 | 3.1 | 1.179022 |
| 2 | not given | 1.44 | not given | 6.279 | 9.601 | 1.178954 |
| 3 | 10.2 | 1.44 | not given | 1 | 13.062 | 1.178847 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.778 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 18.868 | 1.2 | air |  |
| 3 | 22.955 | 4.2 | 1.713 / 53.93 | element 2 |
| 4 | -100.876 | d4 | air |  |
| 5 | -82.74 | 1 | 1.713 / 53.93 | element 3 |
| 6 | 9.729 | 1.7 | air |  |
| 7 | 9.737 | 2.5 | 1.84666 / 23.8 | element 4 |
| 8 | 11.429 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 10.873 | 3.9 | 1.78831 / 47.32 | element 5 |
| 11 | -35.301 | 2.6 | air |  |
| 12 | -10.552 | 4.7 | 1.84666 / 23.8 | element 6 |
| 13 | 14.41 | 0.9 | air |  |
| 14 | 106.55 | 3.3 | 1.7725 / 49.77 | element 7 |
| 15 | -12.358 | 0.1 | air |  |
| 16 | 12.235 | 3.9 | 1.7725 / 49.77 | element 8 |
| 17 | 123.957 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.12 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.7 | mm | 0.0788 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 10.2 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent also prints a middle position, 6.279 and 9.601 for the spaces 4 and 8, but not its
  focal length. It is left out here.
