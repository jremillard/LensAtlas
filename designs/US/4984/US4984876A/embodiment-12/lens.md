# Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.61 to 1.52

- lens: US4984876A/embodiment-12
- source: US4984876A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.8 to 9.2
- f_number: 1.61 to 1.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 17.8 to 9.2 mm at f/1.61 to 1.52. The table gives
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
| 1 | 17.8 | 1.61 | not given | 11.688 | 2.6 | 0.4446543 |
| 2 | not given | not given | not given | 6.162 | 7.321 | 0.4450002 |
| 3 | 9.2 | 1.52 | not given | 1 | 9.599 | 0.4453452 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.886 | 1.2 | 1.80518 / 25.4 |  |
| 2 | 16.437 | 1.55 | air |  |
| 3 | 19.397 | 3.8 | 1.6968 / 56.5 |  |
| 4 | -99.352 | d4 | air |  |
| 5 | -43.601 | 0.9 | 1.6968 / 56.5 |  |
| 6 | 7.705 | 1.4 | air |  |
| 7 | 8.55 | 2.5 | 1.80518 / 25.4 |  |
| 8 | 11.69 | d8 | air |  |
| 9 | infinity | 1.6 | air | stop |
| 10 | -39.214 | 2.1 | 1.7725 / 49.8 |  |
| 11 | -13.591 | 0.1 | air |  |
| 12 | 8.543 | 2.8 | 1.7725 / 49.8 |  |
| 13 | -38.61 | 0.7 | air |  |
| 14 | -17.753 | 3.4 | 1.80518 / 25.4 |  |
| 15 | 7.121 | 0.9 | air |  |
| 16 | 17.264 | 3.1 | 1.78831 / 47.3 |  |
| 17 | -15.192 | 1.5 | air |  |
| 18 | infinity | 8.5 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.8 | mm | 0.0712 | printed | heading of Table 12 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
