# Zoom lens, 9 elements, 22 to 9.2 mm, f/1.63

- lens: US4984876A/embodiment-30
- source: US4984876A
- example: Embodiment 30, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22 to 9.2
- f_number: 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 22 to 9.2 mm at f/1.63. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d20 |
|---|---|---|---|---|---|---|
| 1 | 22 | 1.63 | not given | 12.873 | 1.8 | 2.089335 |
| 2 | not given | not given | not given | 6.965 | 9.579 | 2.089738 |
| 3 | 9.2 | 1.63 | not given | 1 | 12.864 | 2.089751 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.58 | 1.4 | 1.84666 / 23.8 |  |
| 2 | 17.516 | 1.35 | air |  |
| 3 | 19.812 | 6 | 1.7725 / 49.8 |  |
| 4 | -95.136 | d4 | air |  |
| 5 | 30.621 | 1 | 1.7725 / 49.8 |  |
| 6 | 11.301 | 2.3 | air |  |
| 7 | -15.719 | 1 | 1.713 / 53.9 |  |
| 8 | 13.92 | 2.5 | 1.80518 / 25.4 |  |
| 9 | -192.32 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 9.797 | 3.2 | 1.7725 / 49.8 |  |
| 12 | -55.688 | 2.2 | air |  |
| 13 | -12.39 | 2.2 | 1.84666 / 23.8 |  |
| 14 | 11.506 | 1.1 | air |  |
| 15 | 67.549 | 3.1 | 1.7425 / 52.5 |  |
| 16 | -12.763 | 0.1 | air |  |
| 17 | 13.089 | 3.5 | 1.7425 / 52.5 |  |
| 18 | -210.947 | 3 | air |  |
| 19 | infinity | 8.5 | 1.5168 / 64.1 | plate |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22 | mm | 0.088 | printed | heading of Table 30 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- US5296968A prints the same table again. Radius 12 is -55.688 here and has lost its sign there.
- The table was read by an AI from the text of the patent and traced before it was taken.
