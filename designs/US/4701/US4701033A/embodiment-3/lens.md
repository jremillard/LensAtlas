# Zoom lens, 11 elements, 39 to 62 mm, f/3.6 to 4.4

- lens: US4701033A/embodiment-3
- source: US4701033A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 62
- f_number: 3.6 to 4.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable focal length lens system".
It has 11 elements with spherical surfaces only. The focal length is 39 to 62 mm at f/3.6 to 4.4.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.6 | not given | 2.5 | 7.004 | 11.196 | 4.901326 |
| 2 | 50 | 4.1 | not given | 8.669 | 4.945 | 5.655 | 12.50394 |
| 3 | 62 | 4.4 | not given | 15.408 | 3 | 1 | 19.106355 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.284 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 18.667 | 1.5 | air |  |
| 3 | 18.911 | 7.5 | 1.6968 / 56.47 | element 2 |
| 4 | 51.664 | d4 | air |  |
| 5 | -44.048 | 1.3 | 1.7725 / 49.77 | element 3 |
| 6 | 23.246 | 2 | 1.75 / 25.14 | element 4 |
| 7 | 78.478 | d7 | air |  |
| 8 | 33.071 | 1.916 | 1.7725 / 49.77 | element 5 |
| 9 | -48.94 | 0.5 | air |  |
| 10 | 18.415 | 2.1 | 1.713 / 53.93 | element 6 |
| 11 | 153.058 | 0.5 | air |  |
| 12 | -57.13 | 1.788 | 1.80518 / 25.43 | element 7 |
| 13 | 18.633 | 2.156 | air |  |
| 14 | 190.658 | 3.115 | 1.67339 / 29.25 | element 8 |
| 15 | -29.187 | d15 | air |  |
| 16 | -61.755 | 3 | 1.54072 / 47.2 | element 9 |
| 17 | -26.133 | 2.5 | 1.7725 / 49.77 | element 10 |
| 18 | -60.541 | 2.5 | air |  |
| 19 | -24.613 | 2.5 | 1.7725 / 49.77 | element 11 |
| 20 | -69.265 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 62 | mm | 0.248 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed to the second lens unit. FIG. 1 shows it behind that unit,
  whose last surface is 7. The distance is not printed.
