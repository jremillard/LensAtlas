# Zoom lens, 8 elements, 25 to 12.3 mm, f/1.63

- lens: US4984876A/embodiment-15
- source: US4984876A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 12.3
- f_number: 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 25 to 12.3 mm at f/1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d17 |
|---|---|---|---|---|---|---|
| 1 | 25 | 1.63 | not given | 15.027 | 2.9 | 1.281833 |
| 2 | not given | not given | not given | 8.862 | 12.67 | 1.281682 |
| 3 | 12.3 | 1.63 | not given | 1.5 | 18.41 | 1.281635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.41 | 1.3 | 1.80518 / 25.4 |  |
| 2 | 20.361 | 3.8 | 1.691 / 54.8 |  |
| 3 | -218.664 | d3 | air |  |
| 4 | -39.715 | 1 | 1.6975 / 48.3 |  |
| 5 | 8.436 | 2.9 | 1.80518 / 25.4 |  |
| 6 | 18.078 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 94.84 | 2.1 | 1.7725 / 49.8 |  |
| 9 | -27.124 | 0.1 | air |  |
| 10 | 9.372 | 2.9 | 1.7725 / 49.8 |  |
| 11 | 956.7 | 0.5 | air |  |
| 12 | -42.35 | 3.9 | 1.80518 / 25.4 |  |
| 13 | 7.258 | 1.4 | air |  |
| 14 | 39.904 | 3.4 | 1.78831 / 47.3 |  |
| 15 | -14.918 | 2 | air |  |
| 16 | infinity | 8.6 | 1.5168 / 64.1 | plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | heading of Table 15 in text.md |
| f_3 | focal length | position 3 | 12.3 | mm | 0.0492 | printed | heading of Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- US5296968A prints the same table again. Radius 9 is -27.214 here and -27.124 there; radius 14 is
  39.904 here and 3.904 there. With -27.124 and 39.904 both focal lengths are exact.
- Index 5 is printed "1.8.518" and read as 1.80518, the glass of the same Abbe number 25.4 in this
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.
