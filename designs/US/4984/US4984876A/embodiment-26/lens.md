# Zoom lens, 9 elements, 26.3 to 9.2 mm, f/1.63

- lens: US4984876A/embodiment-26
- source: US4984876A
- example: Embodiment 26, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.3 to 9.2
- f_number: 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 26.3 to 9.2 mm at f/1.63. The table gives 3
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
| 1 | 26.3 | 1.63 | not given | 14.736 | 1.9 | 1.8 | 3 | 2.607482 |
| 2 | not given | not given | not given | 5.614 | 11.021 | 1.223 | 3.577 | 2.607686 |
| 3 | 9.2 | 1.63 | not given | 0.8 | 15.836 | 1.722 | 3.078 | 2.607474 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.495 | 1.3 | 1.80518 / 25.4 |  |
| 2 | 17.599 | 1.3 | air |  |
| 3 | 19.3 | 5.6 | 1.691 / 54.8 |  |
| 4 | -139.004 | d4 | air |  |
| 5 | 18.486 | 0.9 | 1.7725 / 49.8 |  |
| 6 | 10.17 | 3 | air |  |
| 7 | -17.232 | 0.9 | 1.6935 / 50.3 |  |
| 8 | 11.259 | 2.6 | 1.80518 / 25.4 |  |
| 9 | 69.596 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 10.858 | 3.1 | 1.7725 / 49.8 |  |
| 12 | -117.81 | 3 | air |  |
| 13 | -12.4 | 3.5 | 1.80518 / 25.4 |  |
| 14 | 13.84 | 0.9 | air |  |
| 15 | 76.945 | 2.9 | 1.7725 / 49.8 |  |
| 16 | -13.904 | 0.1 | air |  |
| 17 | 13.793 | 3.3 | 1.7725 / 49.8 |  |
| 18 | -190.016 | d18 | air |  |
| 19 | infinity | 8.6 | 1.5168 / 64.1 | plate |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.3 | mm | 0.105 | printed | heading of Table 26 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- The list of spaces calls d8 and d9 what are spaces 9 and 10 of the lens table, and prints 2.6 and
  1.9 for the tele end. The lens table has 1.9 and 1.8. With these the sums of spaces 4 and 9 and of
  10 and 18 are the same at all positions, and the focal lengths are exact.
- The table was read by an AI from the text of the patent and traced before it was taken.
