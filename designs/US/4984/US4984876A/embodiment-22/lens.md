# Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.75 to 1.63

- lens: US4984876A/embodiment-22
- source: US4984876A
- example: Embodiment 22, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.8 to 10.2
- f_number: 1.75 to 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 19.8 to 10.2 mm at f/1.75 to 1.63. The table gives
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
| 1 | 19.8 | 1.75 | not given | 11.089 | 2.9 | 1.6 | 2 | 0.367336 |
| 2 | not given | not given | not given | 5.237 | 8.751 | 1.516 | 2.084 | 0.3671581 |
| 3 | 10.2 | 1.63 | not given | 1 | 12.989 | 1.807 | 1.793 | 0.3676763 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.786 | 1.3 | 1.84666 / 23.8 |  |
| 2 | 17.279 | 1.2 | air |  |
| 3 | 20.612 | 3.9 | 1.713 / 53.9 |  |
| 4 | -108.133 | d4 | air |  |
| 5 | -49.914 | 1 | 1.713 / 53.9 |  |
| 6 | 9.569 | 1.7 | air |  |
| 7 | 9.914 | 2.3 | 1.84666 / 23.8 |  |
| 8 | 12.779 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -62.323 | 1.9 | 1.7725 / 49.8 |  |
| 11 | -15.759 | 0.1 | air |  |
| 12 | 8.558 | 2.7 | 1.7725 / 49.8 |  |
| 13 | -242.796 | 0.6 | air |  |
| 14 | -31.879 | 4 | 1.80518 / 25.4 |  |
| 15 | 6.669 | 1.2 | air |  |
| 16 | 16.482 | 2.894 | 1.78831 / 47.3 |  |
| 17 | -21.289 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.8 | mm | 0.0792 | printed | heading of Table 22 in text.md |
| f_3 | focal length | position 3 | 10.2 | mm | 0.0408 | printed | heading of Table 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- US5296968A prints the same table again. Space 13 is 4.0 here and 0.6 there. With 0.6 both focal
  lengths are exact.
- The table was read by an AI from the text of the patent and traced before it was taken.
