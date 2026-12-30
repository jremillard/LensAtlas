# Zoom lens, 11 elements, 72 to 195.8 mm

- lens: US4466708A/table-i
- source: US4466708A
- example: TABLE I in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 195.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 72 to 195.8 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2 behind surface 16, as printed in the patent.
- Aperture: 22.99 mm diameter at the stop.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d20 |
|---|---|---|---|---|
| 1 | 72 | 1.5 | 41 | 37.65458 |
| 2 | 134.9 | 25.84 | 21.49 | 37.67932 |
| 3 | 195.8 | 34.46 | 2.55 | 37.88072 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.61 | 6.5 | 1.5 / 66.4 | element 1 |
| 2 | -208 | 0.2 | air |  |
| 3 | 108.1 | 8.1 | 1.534 / 62 | element 2 |
| 4 | -130 | 3.5 | 1.797 / 26.8 | element 3 |
| 5 | 965.06 | d5 | air |  |
| 6 | -608.86 | 2.3 | 1.794 / 48.2 | element 4 |
| 7 | 21.02 | 5.1 | 1.847 / 23.9 | element 5 |
| 8 | 47.4 | 3.81 | air |  |
| 9 | -61.93 | 2 | 1.815 / 44.9 | element 6 |
| 10 | -717.67 | d10 | air |  |
| 11 | 58.55 | 3.7 | 1.742 / 49.1 | element 7 |
| 12 | -206.21 | 0.2 | air |  |
| 13 | 27.13 | 6.8 | 1.487 / 68.4 | element 8 |
| 14 | -73.05 | 0.59 | air |  |
| 15 | -74.44 | 3 | 1.805 / 25.5 | element 9 |
| 16 | 83.46 | 36.59 | air |  |
| 17 | -16.48 | 2 | 1.843 / 38.7 | element 10 |
| 18 | -31.29 | 0.2 | air |  |
| 19 | 144.41 | 3.4 | 1.796 / 25.5 | element 11 |
| 20 | -79.57 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 3.2172230012 | printed | TABLE I in text.md |
| f_2 | focal length | position 2 | 134.9 | mm | 3.2172230012 | printed | TABLE I in text.md |
| f_3 | focal length | position 3 | 195.8 | mm | 3.2172230012 | printed | TABLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claim prints the Abbe number of the third element as 25.8. The table is kept.
- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 70.6, 132.5, 192.9 (printed 72, 134.9, 195.8) and the lengths from the first surface
  to the image 168.1, 173.0, 162.9 (printed 169.47, 174.25, 163.89).
- No single changed digit explains the difference for certain, so everything is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
