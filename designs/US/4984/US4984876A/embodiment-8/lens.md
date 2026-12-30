# Zoom lens, 8 elements, 21.7 to 11.2 mm, f/1.72 to 1.44

- lens: US4984876A/embodiment-8
- source: US4984876A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.7 to 11.2
- f_number: 1.72 to 1.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 21.7 to 11.2 mm at f/1.72 to 1.44. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 21.7 | 1.72 | not given | 12.879 | 3.3 | 2.346402 |
| 2 | not given | not given | not given | 6.587 | 9.815 | 2.346197 |
| 3 | 11.2 | 1.44 | not given | 1 | 12.801 | 2.346085 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.778 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 19.455 | 1.5 | air |  |
| 3 | 25.369 | 3.8 | 1.6968 / 56.47 | element 2 |
| 4 | -92.901 | d4 | air |  |
| 5 | -69.237 | 1.1 | 1.6968 / 56.47 | element 3 |
| 6 | 10.184 | 1.9 | air |  |
| 7 | 10.012 | 2.3 | 1.84666 / 23.8 | element 4 |
| 8 | 11.66 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 11.651 | 4.3 | 1.7725 / 49.77 | element 5 |
| 11 | -34.395 | 3.2 | air |  |
| 12 | -10.2 | 6.5 | 1.84666 / 23.8 | element 6 |
| 13 | 16.579 | 0.8 | air |  |
| 14 | 86.928 | 3.3 | 1.7725 / 49.77 | element 7 |
| 15 | -13.784 | 0.1 | air |  |
| 16 | 12.794 | 3.9 | 1.7725 / 49.77 | element 8 |
| 17 | 154.764 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.12 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.7 | mm | 0.0868 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 11.2 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent also prints a middle position, 6.587 and 9.815 for the spaces 4 and 8, but not its
  focal length. It is left out here.
