# Zoom lens, 10 elements, 39 to 62 mm, f/3.5 to 4

- lens: US4701033A/embodiment-5
- source: US4701033A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 62
- f_number: 3.5 to 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable focal length lens system".
It has 10 elements with spherical surfaces only. The focal length is 39 to 62 mm at f/3.5 to 4. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.5 | not given | 2 | 5.032 | 12.99 | 10.009319 |
| 2 | 62 | 4 | not given | 13.497 | 2.139 | 3.028 | 22.86291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.478 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 33.038 | 3.3 | 1.6968 / 56.47 | element 2 |
| 3 | 105.233 | 0.15 | air |  |
| 4 | 20.139 | 3.7 | 1.6968 / 56.47 | element 3 |
| 5 | 42.916 | d5 | air |  |
| 6 | -39.345 | 1.1 | 1.7425 / 52.51 | element 4 |
| 7 | 21.444 | 1.7 | 1.84666 / 23.83 | element 5 |
| 8 | 43.595 | d8 | air |  |
| 9 | 47.768 | 1.777 | 1.7725 / 49.77 | element 6 |
| 10 | -48.305 | 0.15 | air |  |
| 11 | 20.195 | 1.75 | 1.72 / 50.31 | element 7 |
| 12 | 132.66 | 0.28 | air |  |
| 13 | -75.7 | 1.222 | 1.80518 / 25.43 | element 8 |
| 14 | 23.071 | 2.913 | air |  |
| 15 | 54.355 | 2.785 | 1.66446 / 35.84 | element 9 |
| 16 | -32.663 | d16 | air |  |
| 17 | -17.493 | 1.8 | 1.7725 / 49.77 | element 10 |
| 18 | -62.281 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 62 | mm | 0.248 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed to the second lens unit. FIG. 1 shows it behind that unit,
  whose last surface is 8. The distance is not printed.
