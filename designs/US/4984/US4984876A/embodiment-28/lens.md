# Zoom lens, 9 elements, 22.2 to 9.2 mm, f/1.9 to 1.63

- lens: US4984876A/embodiment-28
- source: US4984876A
- example: Embodiment 28, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.2 to 9.2
- f_number: 1.9 to 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 22.2 to 9.2 mm at f/1.9 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.2 | 1.9 | not given | 12.094 | 1.5 | 1.5 | 2 | 0.663568 |
| 2 | not given | not given | not given | 6.179 | 7.415 | 1.603 | 1.897 | 0.6637264 |
| 3 | 9.2 | 1.63 | not given | 0.8 | 12.794 | 2.288 | 1.212 | 0.6638717 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.821 | 1.3 | 1.84666 / 23.8 |  |
| 2 | 17.042 | 1.2 | air |  |
| 3 | 19.503 | 4.8 | 1.713 / 53.9 |  |
| 4 | -90.072 | d4 | air |  |
| 5 | 41.743 | 0.9 | 1.78831 / 47.3 |  |
| 6 | 12.21 | 2.1 | air |  |
| 7 | -12.39 | 0.9 | 1.717 / 47.9 |  |
| 8 | 15.049 | 2.3 | 1.80518 / 25.4 |  |
| 9 | -43.586 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 161.125 | 2.1 | 1.7725 / 49.8 |  |
| 12 | -19.907 | 0.1 | air |  |
| 13 | 8.02 | 2.9 | 1.7725 / 49.8 |  |
| 14 | -6231.694 | 0.5 | air |  |
| 15 | -42.416 | 3.5 | 1.80518 / 25.4 |  |
| 16 | 5.752 | 1.2 | air |  |
| 17 | 16.835 | 2.7 | 1.78831 / 47.3 |  |
| 18 | -25.029 | d18 | air |  |
| 19 | infinity | 8.5 | 1.5168 / 64.1 | plate |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.2 | mm | 0.0888 | printed | heading of Table 28 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- The list of spaces calls d8 and d9 what are spaces 9 and 10 of the lens table. So read, the sums
  of spaces 4 and 9 and of 10 and 18 are the same at all positions, and the focal lengths are exact.
- The table was read by an AI from the text of the patent and traced before it was taken.
