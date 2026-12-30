# Zoom lens, 9 elements, 26.3 to 9.2 mm, f/1.63

- lens: US4984876A/embodiment-29
- source: US4984876A
- example: Embodiment 29, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.3 to 9.2
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 26.3 to 9.2 mm at f/1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d20 |
|---|---|---|---|---|---|---|
| 1 | 26.3 | 1.63 | not given | 14.67 | 2 | 2.849849 |
| 2 | not given | not given | not given | 2.507 | 15.208 | 2.850325 |
| 3 | 9.2 | 1.63 | not given | 0.8 | 15.856 | 2.850398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.544 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 17.067 | 1.3 | air |  |
| 3 | 18.586 | 5.7 | 1.691 / 54.8 | element 2 |
| 4 | -133.219 | d4 | air |  |
| 5 | 17.832 | 0.9 | 1.7725 / 49.8 | element 3 |
| 6 | 9.572 | 2.9 | air |  |
| 7 | -16.184 | 0.9 | 1.6935 / 50.3 | element 4 |
| 8 | 10.878 | 2.6 | 1.80518 / 25.4 | element 5 |
| 9 | 110.835 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 10.928 | 3.1 | 1.7725 / 49.8 | element 6 |
| 12 | -138.397 | 3.25 | air |  |
| 13 | -12.325 | 3.9 | 1.84666 / 23.8 | element 7 |
| 14 | 14.638 | 0.8 | air |  |
| 15 | 75.983 | 3 | 1.7725 / 49.8 | element 8 |
| 16 | -13.42 | 0.1 | air |  |
| 17 | 13.24 | 3.4 | 1.7725 / 49.8 | element 9 |
| 18 | -460.552 | 3 | air |  |
| 19 | infinity | 8.6 | 1.5168 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.3 | mm | 0.105 | printed | lens table of Embodiment 29 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.051 | printed | lens table of Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
