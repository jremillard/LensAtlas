# Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.52 to 1.44

- lens: US4984876A/embodiment-17
- source: US4984876A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.8 to 8.2
- f_number: 1.52 to 1.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 15.8 to 8.2 mm at f/1.52 to 1.44. The table gives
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
| 1 | 15.8 | 1.52 | not given | 8.663 | 2.6 | 1.6 | 2 | 0.2546786 |
| 2 | not given | not given | not given | 4.533 | 6.73 | 1.498 | 2.102 | 0.2543881 |
| 3 | 8.2 | 1.44 | not given | 1 | 10.263 | 1.718 | 1.882 | 0.254177 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.865 | 1.2 | 1.84666 / 23.8 |  |
| 2 | 15.309 | 1.2 | air |  |
| 3 | 18.469 | 4.6 | 1.713 / 53.9 |  |
| 4 | -87.899 | d4 | air |  |
| 5 | -96.202 | 0.9 | 1.713 / 53.9 |  |
| 6 | 7.61 | 1.8 | air |  |
| 7 | 7.573 | 2.3 | 1.84666 / 23.8 |  |
| 8 | 8.174 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 9.203 | 3.2 | 1.7725 / 49.8 |  |
| 11 | -30.213 | 2 | air |  |
| 12 | -9.498 | 2.9 | 1.84666 / 23.8 |  |
| 13 | 11.899 | 0.9 | air |  |
| 14 | 155.257 | 3.4 | 1.7725 / 49.8 |  |
| 15 | -10.43 | 0.1 | air |  |
| 16 | 11.492 | 4.2 | 1.7725 / 49.8 |  |
| 17 | -188.336 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.8 | mm | 0.0632 | printed | heading of Table 17 in text.md |
| f_3 | focal length | position 3 | 8.2 | mm | 0.0328 | printed | heading of Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- The row of surface 18 repeats that of surface 17 in the text of this patent. The glass block is
  from US5296968A, which prints the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.
