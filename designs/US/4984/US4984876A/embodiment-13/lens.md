# Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.65 to 1.52

- lens: US4984876A/embodiment-13
- source: US4984876A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.8 to 9.2
- f_number: 1.65 to 1.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 17.8 to 9.2 mm at f/1.65 to 1.52. The table gives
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
| 1 | 17.8 | 1.65 | not given | 11.726 | 2.6 | 0.008203913 |
| 2 | not given | not given | not given | 6.18 | 7.304 | 0.008384232 |
| 3 | 9.2 | 1.52 | not given | 1 | 9.574 | 0.008592794 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.886 | 1.2 | 1.80518 / 25.4 |  |
| 2 | 16.437 | 1.55 | air |  |
| 3 | 20.247 | 3.8 | 1.6968 / 56.5 |  |
| 4 | -81.416 | d4 | air |  |
| 5 | -47.194 | 0.9 | 1.6968 / 56.5 |  |
| 6 | 7.676 | 1.4 | air |  |
| 7 | 8.472 | 2.5 | 1.80518 / 25.4 |  |
| 8 | 11.395 | d8 | air |  |
| 9 | infinity | 1.6 | air | stop |
| 10 | -42.162 | 2.2 | 1.7725 / 49.8 |  |
| 11 | -13.321 | 0.1 | air |  |
| 12 | 8.173 | 2.8 | 1.7725 / 49.8 |  |
| 13 | -78.403 | 0.6 | air |  |
| 14 | -23.791 | 3.4 | 1.80518 / 25.4 |  |
| 15 | 6.337 | 2.1 | air |  |
| 16 | 14.63 | 3.1 | 1.78831 / 47.3 |  |
| 17 | -15.984 | 1.5 | air |  |
| 18 | infinity | 8.5 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.8 | mm | 0.0712 | printed | heading of Table 13 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- US5296968A prints the same table again. Radius 6 is 7.676 here and 7.686 there. With 7.676 both
  focal lengths are exact.
- The row of surface 18 is damaged in the text of this patent (1.5 mm of air). The glass block is
  from US5296968A.
- The table was read by an AI from the text of the patent and traced before it was taken.
