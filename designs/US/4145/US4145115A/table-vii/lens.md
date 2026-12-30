# Zoom lens, 17 elements, 89 to 176 mm, f/3.6

- lens: US4145115A/table-vii
- source: US4145115A
- example: Table VII in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 89 to 176
- f_number: 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 89 to 176 mm at f/3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d10 | d15 | d18 | d28 |
|---|---|---|---|---|---|
| 1 | 89 | 0.5 | 25.786 | 14.054 | 38.71259 |
| 2 | 135 | 23.824 | 14.082 | 2.435 | 38.30006 |
| 3 | 176 | 35.146 | 1.955 | 3.241 | 37.79917 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.31 | 3.5 | 1.805 / 25.5 | element 1 |
| 2 | 107.429 | 7.3 | 1.639 / 45.1 | element 2 |
| 3 | -2049.682 | 0.3 | air |  |
| 4 | 83.806 | 3.5 | 1.805 / 25.5 | element 3 |
| 5 | 56.142 | 10.5 | 1.487 / 70.4 | element 4 |
| 6 | -1643.263 | 1.7 | air |  |
| 7 | -218.64 | 3 | 1.773 / 49.6 | element 5 |
| 8 | 1561.668 | 2.1 | air |  |
| 9 | -340.717 | 4 | 1.757 / 36.3 | element 6 |
| 10 | -151.315 | d10 | air |  |
| 11 | -166.461 | 2 | 1.569 / 63.1 | element 7 |
| 12 | 47.339 | 4.7 | air |  |
| 13 | -61.492 | 2 | 1.62 / 60.3 | element 8 |
| 14 | 40.353 | 4.8 | 1.728 / 28.3 | element 9 |
| 15 | -2054.72 | d15 | air |  |
| 16 | 430.672 | 6.5 | 1.487 / 70.4 | element 10 |
| 17 | -37.183 | 2 | 1.805 / 25.5 | element 11 |
| 18 | -59.066 | d18 | air |  |
| 19 | 81.384 | 3.87 | 1.487 / 70.4 | element 12 |
| 20 | -187.53 | 0.3 | air |  |
| 21 | 29.707 | 8.112 | 1.487 / 70.4 | element 13 |
| 22 | 304.826 | 2 | 1.664 / 35.9 | element 14 |
| 23 | 58.333 | 39.309 | air |  |
| 24 | -20.933 | 1.6 | 1.834 / 37.3 | element 15 |
| 25 | 65.666 | 7 | 1.487 / 70.4 | element 16 |
| 26 | -33.525 | 0.267 | air |  |
| 27 | 68.486 | 4.5 | 1.805 / 25.5 | element 17 |
| 28 | -189.489 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 89 | mm | 0.356 | printed | Table VII in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | Table VII in text.md |
| f_3 | focal length | position 3 | 176 | mm | 0.704 | printed | Table VII in text.md |
| f_a | focal length of the doublet L1, L2 | surfaces 1 to 3 | 241.7 | mm | 1.8 | printed | text.md, Table IX |
| f_b | focal length of the doublet L3, L4 | surfaces 4 to 6 | 231.2 | mm | 0.6 | printed | text.md, Table IX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the zoom table are nominal ("substantially 90 to 180 millimeters"): the
  calculated ones are up to 1 % larger, while the image stays in place (37.80 to 38.71 behind the
  last surface; the patent prints 38.2).
- D6 is printed as 42.0, the value for the closest object. Used: 1.7, the value for a far object
  that the text gives.
- For close objects D6 grows to 42.
- The text says that the diaphragm is just in front of element L12.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful value** `f_1` (calculated 89.4455): the reason is given in the notes above.
