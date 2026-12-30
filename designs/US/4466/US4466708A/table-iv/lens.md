# Zoom lens, 11 elements, 70 to 199.9 mm

- lens: US4466708A/table-iv
- source: US4466708A
- example: TABLE IV in text.md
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
- Stop: 23.86 behind surface 18, as printed in the patent. It lies behind the last lens.
- Aperture: 30.49 mm diameter at the stop.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d18 |
|---|---|---|---|---|
| 1 | 70 | 0.88 | 46.23 | 64.77163 |
| 2 | 135 | 10.12 | 23.36 | 64.74601 |
| 3 | 199.9 | 13.36 | 0.5 | 64.6074 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.78 | 3.5 | 1.837 / 23.6 | element 1 |
| 2 | 35.72 | 9 | 1.554 | element 2 |
| 3 | -1501.55 | 0.35 | air |  |
| 4 | 37.45 | 7 | 1.485 / 68.5 | element 3 |
| 5 | -807.56 | d5 | air |  |
| 6 | -260.37 | 2 | 1.728 / 54.7 | element 4 |
| 7 | 28.81 | 4 | air |  |
| 8 | -61.32 | 1.8 | 1.788 / 43.4 | element 5 |
| 9 | 21.6 | 4.5 | 1.854 / 23.1 | element 6 |
| 10 | 151.89 | d10 | air |  |
| 11 | 50.66 | 8.5 | 1.492 / 65.4 | element 7 |
| 12 | -27.43 | 1.5 | 1.849 / 23.1 | element 8 |
| 13 | -66.89 | 9.99 | air |  |
| 14 | 91.86 | 5 | 1.794 / 34.7 | element 9 |
| 15 | -84.59 | 25.25 | air |  |
| 16 | -29.2 | 2 | 1.86 / 42.5 | element 10 |
| 17 | 42.78 | 4 | 1.634 / 49.8 | element 11 |
| 18 | -34.1 | d18 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.9419628965 | printed | TABLE IV in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.9419628965 | printed | TABLE IV in text.md |
| f_3 | focal length | position 3 | 199.9 | mm | 0.9419628965 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 70.4, 135.7, 200.8 (printed 70, 135, 199.9) and the lengths from the first surface
  to the image 200.3, 186.6, 166.9 (printed 202.87, 189.23, 169.56).
- The index of the second element is printed as "15.54": 1.554.
- The table was read by an AI from the text of the patent and traced before it was taken.
