# Zoom lens, 11 elements, 70 to 199.9 mm

- lens: US4466708A/table-ii
- source: US4466708A
- example: TABLE II in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 199.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 70 to 199.9 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 9.68 behind surface 19, as printed in the patent. It lies behind the last lens.
- Aperture: 28.04 mm diameter at the stop.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d19 |
|---|---|---|---|---|
| 1 | 70 | 0.5 | 71.45 | 51.05168 |
| 2 | 135 | 15.31 | 35.97 | 49.01216 |
| 3 | 199.9 | 20.5 | 0.5 | 45.89431 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.89 | 3.5 | 1.805 / 25.5 | element 1 |
| 2 | 42.1 | 9 | 1.665 / 51.7 | element 2 |
| 3 | 6349.49 | 0.35 | air |  |
| 4 | 74.28 | 6 | 1.482 / 71.1 | element 3 |
| 5 | -2197.53 | d5 | air |  |
| 6 | -277.73 | 2 | 1.785 / 48.5 | element 4 |
| 7 | 48.38 | 4.8 | air |  |
| 8 | -100.61 | 2 | 1.745 / 48.5 | element 5 |
| 9 | 28.54 | 4 | 1.817 / 25 | element 6 |
| 10 | 201.69 | d10 | air |  |
| 11 | 80.69 | 3.5 | 1.487 / 70.4 | element 7 |
| 12 | -195.77 | 0.2 | air |  |
| 13 | 32.44 | 6.5 | 1.487 / 70.4 | element 8 |
| 14 | -90.94 | 1.5 | 1.793 / 26 | element 9 |
| 15 | 212.82 | 32.94 | air |  |
| 16 | 225.23 | 5 | 1.805 / 25.5 | element 10 |
| 17 | -131.05 | 8.02 | air |  |
| 18 | -24.27 | 2 | 1.809 / 40.4 | element 11 |
| 19 | -55.49 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 7.158573639 | printed | TABLE II in text.md |
| f_2 | focal length | position 2 | 135 | mm | 7.158573639 | printed | TABLE II in text.md |
| f_3 | focal length | position 3 | 199.9 | mm | 7.158573639 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 72.0, 136.4, 193.4 (printed 70, 135, 199.9) and the lengths from the first surface
  to the image 214.3, 191.6, 158.2 (printed 212.94, 192.27, 161.95).
- No single changed digit explains the difference for certain, so everything is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
