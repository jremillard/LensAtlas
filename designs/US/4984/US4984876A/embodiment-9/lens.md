# Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.63

- lens: US4984876A/embodiment-9
- source: US4984876A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.8 to 10.2
- f_number: 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 19.8 to 10.2 mm at f/1.63. The table gives 3
positions.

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
| 1 | 19.8 | 1.63 | not given | 11.434 | 2.9 | 0.6008628 |
| 2 | not given | not given | not given | 6.261 | 9.569 | 0.6008624 |
| 3 | 10.2 | 1.63 | not given | 1 | 13.063 | 0.6008749 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.667 | 1.3 | 1.84666 / 23.8 |  |
| 2 | 18.416 | 1.2 | air |  |
| 3 | 21.997 | 3.8 | 1.713 / 53.9 |  |
| 4 | -123.452 | d4 | air |  |
| 5 | -56.919 | 1 | 1.713 / 53.9 |  |
| 6 | 9.489 | 1.7 | air |  |
| 7 | 9.877 | 2.3 | 1.84666 / 23.8 |  |
| 8 | 12.643 | d8 | air |  |
| 9 | infinity | 1.7 | air | stop |
| 10 | -44.421 | 2.1 | 1.7725 / 49.8 |  |
| 11 | -15.558 | 0.1 | air |  |
| 12 | 8.742 | 2.7 | 1.7725 / 49.8 |  |
| 13 | -222.09 | 0.6 | air |  |
| 14 | -28.988 | 4.007 | 1.80518 / 25.4 |  |
| 15 | 7.07 | 1.28 | air |  |
| 16 | 17.346 | 3.5 | 1.78831 / 47.3 |  |
| 17 | -16.442 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.8 | mm | 0.0792 | printed | heading of Table 9 in text.md |
| f_3 | focal length | position 3 | 10.2 | mm | 0.0408 | printed | heading of Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- Misprint corrected: radius 12 is printed 8.472. With it the focal lengths are 3.6 percent too
  short at both ends. With 8.742, two digits exchanged, they are 19.799 and 10.200 as printed, and
  the middle one is 13.500. The picture on the axis is four times sharper at the tele end.
- The table was read by an AI from the text of the patent and traced before it was taken.
