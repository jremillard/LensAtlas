# Zoom lens, 9 elements, 22.2 to 9.2 mm, f/1.68 to 1.63

- lens: US4984876A/embodiment-33
- source: US4984876A
- example: Embodiment 33, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.2 to 9.2
- f_number: 1.68 to 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 22.2 to 9.2 mm at f/1.68 to 1.63. The table gives
3 positions.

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
| 1 | 22.2 | 1.68 | not given | 13.359 | 1.5 | 0.09984254 |
| 2 | not given | not given | not given | 8.236 | 8.319 | 0.1002386 |
| 3 | 9.2 | 1.63 | not given | 1 | 12.31 | 0.1004447 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.631 | 1.3 | 1.84666 / 23.8 |  |
| 2 | 17.079 | 1.2 | air |  |
| 3 | 18.863 | 5.5 | 1.713 / 53.9 |  |
| 4 | -142.2 | d4 | air |  |
| 5 | 30.043 | 0.9 | 1.78831 / 47.3 |  |
| 6 | 11.402 | 2.2 | air |  |
| 7 | -13.585 | 0.9 | 1.717 / 47.9 |  |
| 8 | 16.162 | 2.2 | 1.80518 / 25.4 |  |
| 9 | -71.183 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | -267.072 | 1.9 | 1.7725 / 49.8 |  |
| 12 | -17.205 | 0.1 | air |  |
| 13 | 8.284 | 3.3 | 1.7725 / 49.8 |  |
| 14 | -95.924 | 0.35 | air |  |
| 15 | -30.68 | 3.5 | 1.80518 / 25.4 |  |
| 16 | 6.119 | 1 | air |  |
| 17 | 15.508 | 2.6 | 1.78831 / 47.3 |  |
| 18 | -21.578 | 1.5 | air |  |
| 19 | infinity | 8.5 | 1.5168 / 64.1 | plate |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.2 | mm | 0.0888 | printed | heading of Table 33 in text.md |
| f_3 | focal length | position 3 | 9.2 | mm | 0.0368 | printed | heading of Table 33 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- Misprint corrected: space 16 is printed 0.100. With it the focal lengths are 2.3 percent too short
  at both ends. With 1.000 they are 22.201 and 9.200 as printed, and the middle one is 14.000.
- The table was read by an AI from the text of the patent and traced before it was taken.
