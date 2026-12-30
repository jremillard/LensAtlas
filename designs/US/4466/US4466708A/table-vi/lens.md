# Zoom lens, 11 elements, 72 to 196.1 mm

- lens: US4466708A/table-vi
- source: US4466708A
- example: TABLE VI in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 196.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 72 to 196.1 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2 behind surface 15, as printed in the patent.
- Aperture: 25.37 mm diameter at the stop.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d19 |
|---|---|---|---|---|
| 1 | 72 | 1.5 | 45.48 | 37.643 |
| 2 | 135 | 22.74 | 23.14 | 37.02317 |
| 3 | 196.1 | 30.29 | 1.5 | 36.27171 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.76 | 6.5 | 1.517 / 64.2 | element 1 |
| 2 | -187.65 | 0.2 | air |  |
| 3 | 93.47 | 8.1 | 1.517 / 64.2 | element 2 |
| 4 | -116.67 | 3.5 | 1.755 / 27.5 | element 3 |
| 5 | 589.22 | d5 | air |  |
| 6 | 557.43 | 2 | 1.691 / 54.7 | element 4 |
| 7 | 41.2 | 4 | air |  |
| 8 | -49.37 | 2 | 1.64 / 60.2 | element 5 |
| 9 | 25.9 | 5.35 | 1.679 / 30.8 | element 6 |
| 10 | 522.41 | d10 | air |  |
| 11 | 52.43 | 3.7 | 1.565 / 48.2 | element 7 |
| 12 | -126.28 | 0.2 | air |  |
| 13 | 32.66 | 6.8 | 1.517 / 64.2 | element 8 |
| 14 | -71.33 | 2.73 | 1.785 / 25.7 | element 9 |
| 15 | 99.3 | 43.53 | air |  |
| 16 | -18.06 | 2 | 1.744 / 44.9 | element 10 |
| 17 | -38.92 | 0.2 | air |  |
| 18 | 151.19 | 3.4 | 1.663 / 32.8 | element 11 |
| 19 | -66.42 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 7.0964968524 | printed | TABLE VI in text.md |
| f_2 | focal length | position 2 | 135 | mm | 7.0964968524 | printed | TABLE VI in text.md |
| f_3 | focal length | position 3 | 196.1 | mm | 7.0964968524 | printed | TABLE VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 71.1, 132.2, 189.6 (printed 72, 135, 196.1) and the lengths from the first surface
  to the image 178.8, 177.1, 162.3 (printed 183.21, 182.105, 168.03).
- No single changed digit explains the difference for certain, so everything is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
