# Zoom lens, 8 elements, 20.3 to 9.2 mm, f/1.75 to 1.61

- lens: US4984876A/embodiment-20
- source: US4984876A
- example: Embodiment 20, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.3 to 9.2
- f_number: 1.75 to 1.61
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 20.3 to 9.2 mm at f/1.75 to 1.61. The table gives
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.3 | 1.75 | not given | 11.334 | 2.6 | 1.5 | 2 | 1.863655 |
| 2 | not given | not given | not given | 5.601 | 8.33 | 1.415 | 2.085 | 1.864195 |
| 3 | 9.2 | 1.61 | not given | 1 | 12.934 | 1.866 | 1.634 | 1.863301 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.598 | 1.2 | 1.80518 / 25.4 |  |
| 2 | 16.831 | 1.1 | air |  |
| 3 | 21.347 | 4.2 | 1.713 / 53.9 |  |
| 4 | -73.662 | d4 | air |  |
| 5 | -60.811 | 1 | 1.713 / 53.9 |  |
| 6 | 8.651 | 1.9 | air |  |
| 7 | 8.457 | 2.2 | 1.84666 / 23.8 |  |
| 8 | 9.546 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 9.944 | 3.9 | 1.78831 / 47.3 |  |
| 11 | -23.192 | 1.6 | air |  |
| 12 | -10.234 | 4 | 1.80518 / 25.4 |  |
| 13 | 11.457 | 0.9 | air |  |
| 14 | 70.576 | 2.7 | 1.7725 / 49.8 |  |
| 15 | -13.77 | 0.1 | air |  |
| 16 | 12.779 | 3.3 | 1.7725 / 49.8 |  |
| 17 | 231.473 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.3 | mm | 0.0812 | printed | heading of Table 20 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the distance d8 at position 2 is 8.33; LensAtlas had 8.333 before, while
  the patent prints 8.33. Text of the patent.
