# Zoom lens, 9 elements, 14.8 to 7.65 mm, f/1.63

- lens: US4984876A/embodiment-27
- source: US4984876A
- example: Embodiment 27, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.8 to 7.65
- f_number: 1.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 14.8 to 7.65 mm at f/1.63. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.8 | 1.63 | not given | 8.218 | 1.5 | 1.5 | 2 | 1.860287 |
| 2 | not given | not given | not given | 4.501 | 5.217 | 1.804 | 1.696 | 1.86035 |
| 3 | 7.65 | 1.63 | not given | 0.8 | 8.918 | 2.253 | 1.247 | 1.860264 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.107 | 1.2 | 1.84666 / 23.8 |  |
| 2 | 15.861 | 1.1 | air |  |
| 3 | 18.975 | 4.8 | 1.7725 / 49.8 |  |
| 4 | -101.514 | d4 | air |  |
| 5 | 21.211 | 0.9 | 1.781 / 44.6 |  |
| 6 | 8.919 | 2.4 | air |  |
| 7 | -13.384 | 0.9 | 1.72 / 50.3 |  |
| 8 | 15.208 | 2 | 1.84666 / 23.8 |  |
| 9 | -190.19 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 8.334 | 2.9 | 1.7725 / 49.8 |  |
| 12 | -33.264 | 1.9 | air |  |
| 13 | -8.91 | 1.9 | 1.84666 / 23.8 |  |
| 14 | 10.559 | 1 | air |  |
| 15 | 70.057 | 3.3 | 1.7425 / 52.5 |  |
| 16 | -9.925 | 0.1 | air |  |
| 17 | 12.062 | 3.8 | 1.7425 / 52.5 |  |
| 18 | -91.78 | d18 | air |  |
| 19 | infinity | 8 | 1.5168 / 64.1 | plate |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.8 | mm | 0.0592 | printed | heading of Table 27 in text.md |
| f_3 | focal length | position 3 | 7.65 | mm | 0.0306 | printed | heading of Table 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the two ends only.
- Stop: the text says that the diaphragm is in front of the third lens unit. It is the plane surface
  in air.
- The list of spaces calls d8 and d9 what are spaces 9 and 10 of the lens table. So read, the sums
  of spaces 4 and 9 and of 10 and 18 are the same at all positions, and the focal lengths are exact.
- The table was read by an AI from the text of the patent and traced before it was taken.
