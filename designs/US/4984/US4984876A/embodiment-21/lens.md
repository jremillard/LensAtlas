# Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.63

- lens: US4984876A/embodiment-21
- source: US4984876A
- example: Embodiment 21, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.8 to 8.2
- f_number: 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 15.8 to 8.2 mm at f/1.63. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.8 | 1.63 | not given | 8.398 | 2.5 | 1.6 | 2 | 0.1229042 |
| 2 | not given | not given | not given | 4.383 | 6.515 | 1.495 | 2.105 | 0.1229694 |
| 3 | 8.2 | 1.63 | not given | 1 | 9.898 | 1.727 | 1.873 | 0.1228177 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.317 | 1.2 | 1.84666 / 23.8 |  |
| 2 | 14.351 | 1.2 | air |  |
| 3 | 16.766 | 4.5 | 1.713 / 53.9 |  |
| 4 | -90.68 | d4 | air |  |
| 5 | -80.837 | 0.9 | 1.713 / 53.9 |  |
| 6 | 6.961 | 1.5 | air |  |
| 7 | 7.082 | 2 | 1.84666 / 23.8 |  |
| 8 | 8.12 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.607 | 3 | 1.78831 / 47.3 |  |
| 11 | -19.673 | 1.9 | air |  |
| 12 | -7.328 | 2.7 | 1.84666 / 23.8 |  |
| 13 | 12.548 | 0.7 | air |  |
| 14 | -159.427 | 3.1 | 1.78831 / 47.3 |  |
| 15 | -9.046 | 0.1 | air |  |
| 16 | 11.398 | 3 | 1.78831 / 47.3 |  |
| 17 | 240.408 | d17 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.1 | plate |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.8 | mm | 0.0632 | printed | heading of Table 21 in text.md |
| f_3 | focal length | position 3 | 8.2 | mm | 0.0328 | printed | heading of Table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- US5296968A prints the same table again. The glass column is one row off at surfaces 11 and 12 in
  the text of this patent. The rows are from there.
- The table was read by an AI from the text of the patent and traced before it was taken.
