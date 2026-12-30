# Zoom lens, 11 elements, 70 to 200.1 mm

- lens: US4466708A/table-vii
- source: US4466708A
- example: TABLE VII in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 200.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 70 to 200.1 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 25.72 behind surface 18, as printed in the patent. It lies behind the last lens.
- Aperture: 30.49 mm diameter at the stop.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d18 |
|---|---|---|---|---|
| 1 | 70 | 0.5 | 60.85 | 65.86035 |
| 2 | 135 | 13.15 | 30.67 | 66.22231 |
| 3 | 200.1 | 17.57 | 0.5 | 66.86605 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.78 | 3.5 | 1.837 / 23.6 | element 1 |
| 2 | 39.2 | 8 | 1.585 / 56.1 | element 2 |
| 3 | 1101.93 | 0.35 | air |  |
| 4 | 59.82 | 5 | 1.469 / 71 | element 3 |
| 5 | -965.01 | d5 | air |  |
| 6 | -1904.32 | 4.5 | 1.849 / 23.2 | element 4 |
| 7 | -55.47 | 1.8 | 1.697 / 63.2 | element 5 |
| 8 | 41.13 | 4 | air |  |
| 9 | -52.09 | 2 | 1.67 / 58.6 | element 6 |
| 10 | 121.67 | d10 | air |  |
| 11 | 43.19 | 8.5 | 1.492 / 65.4 | element 7 |
| 12 | -27.18 | 1.5 | 1.849 / 23.1 | element 8 |
| 13 | -79.28 | 16.06 | air |  |
| 14 | 112.81 | 5 | 1.839 / 30.6 | element 9 |
| 15 | -63.6 | 17 | air |  |
| 16 | -29.31 | 2 | 1.744 / 48.8 | element 10 |
| 17 | 47.23 | 4 | 1.491 / 76.1 | element 11 |
| 18 | -45.85 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 2.0595602022 | printed | TABLE VII in text.md |
| f_2 | focal length | position 2 | 135 | mm | 2.0595602022 | printed | TABLE VII in text.md |
| f_3 | focal length | position 3 | 200.1 | mm | 2.0595602022 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 70.0, 135.3, 202.0 (printed 70, 135, 200.1) and the lengths from the first surface
  to the image 210.4, 193.3, 168.1 (printed 210.27, 192.76, 167.05).
- The table was read by an AI from the text of the patent and traced before it was taken.
