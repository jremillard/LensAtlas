# Zoom lens, 8 elements, 22.2 to 9.2 mm, f/1.71 to 1.63

- lens: US4984876A/embodiment-11
- source: US4984876A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.2 to 9.2
- f_number: 1.71 to 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 22.2 to 9.2 mm at f/1.71 to 1.63. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 22.2 | 1.71 | not given | 13.316 | 2.7 | 0.7213359 |
| 2 | not given | not given | not given | 8.211 | 9.666 | 0.7215198 |
| 3 | 9.2 | 1.63 | not given | 1 | 13.743 | 0.7216632 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.974 | 1.3 | 1.84666 / 23.8 |  |
| 2 | 16.978 | 1.2 | air |  |
| 3 | 19.394 | 4.9 | 1.713 / 53.9 |  |
| 4 | -119.47 | d4 | air |  |
| 5 | -85.161 | 0.9 | 1.7725 / 49.8 |  |
| 6 | 8.127 | 1.5 | air |  |
| 7 | 8.753 | 2.4 | 1.84666 / 23.8 |  |
| 8 | 11.363 | d8 | air |  |
| 9 | infinity | 1.6 | air | stop |
| 10 | -84.542 | 2.3 | 1.7725 / 49.8 |  |
| 11 | -16.024 | 0.1 | air |  |
| 12 | 8.265 | 2.9 | 1.7725 / 49.8 |  |
| 13 | -273.002 | 0.4 | air |  |
| 14 | -38.094 | 3.5 | 1.80518 / 25.4 |  |
| 15 | 6.241 | 1 | air |  |
| 16 | 13.884 | 2.9 | 1.78831 / 47.3 |  |
| 17 | -27.012 | 1.5 | air |  |
| 18 | infinity | 8.5 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.2 | mm | 0.0888 | printed | heading of Table 11 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
