# Zoom projection lens, 16 elements, 21.3 to 42.59 mm

- lens: US7586690B2/example-3
- source: US7586690B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.299 to 42.586
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 16 elements with spherical surfaces only. The focal length is 21.3 to 42.59 mm. The last
block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: 16.48 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d9 | d14 | d17 | d21 | d28 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 21.299 | 29.92 | 34.66 | 3.1 | 1.51 | 0.47 | 26.37598 |
| 2 | 42.586 | 5.88 | 13.61 | 3.14 | 20.66 | 26.37 | 26.39638 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.46 | 7.4 | 1.713 / 53.9 | element 1 |
| 2 | 241.21 | 0.2 | air |  |
| 3 | 57.14 | 2.3 | 1.6779 / 55.3 | element 2 |
| 4 | 31.26 | 8.17 | air |  |
| 5 | 150.38 | 1.95 | 1.80518 / 25.4 | element 3 |
| 6 | 43.69 | 6.29 | air |  |
| 7 | -181.24 | 6.11 | 1.7725 / 49.6 | element 4 |
| 8 | -65.35 | 1.8 | 1.497 / 81.6 | element 5 |
| 9 | 52.48 | d9 | air |  |
| 10 | -1007.98 | 1.6 | 1.713 / 53.9 | element 6 |
| 11 | 29.16 | 8.13 | 1.72047 / 34.7 | element 7 |
| 12 | -53.65 | 0.52 | air |  |
| 13 | -42.21 | 1.4 | 1.51742 / 52.4 | element 8 |
| 14 | -78.33 | d14 | air |  |
| 15 | infinity | 4 | air | stop |
| 16 | 60.41 | 4.48 | 1.51633 / 64.1 | element 9 |
| 17 | -83.73 | d17 | air |  |
| 18 | -44.43 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | -79.9 | 0.2 | air |  |
| 20 | 237.87 | 3.79 | 1.48749 / 70.2 | element 11 |
| 21 | -46.44 | d21 | air |  |
| 22 | 56.25 | 1.2 | 1.80518 / 25.4 | element 12 |
| 23 | 31.3 | 5.38 | air |  |
| 24 | -19.8 | 1 | 1.83481 / 42.7 | element 13 |
| 25 | 98.01 | 8.49 | 1.497 / 81.6 | element 14 |
| 26 | -24.52 | 0.2 | air |  |
| 27 | 277.62 | 8.69 | 1.58913 / 61.2 | element 15 |
| 28 | -33.35 | d28 | air |  |
| 29 | 73.538 | 4.66 | 1.58913 / 61.2 | element 16 |
| 30 | infinity | 12 | air |  |
| 31 | infinity | 31.7 | 1.51633 / 64.1 | glass block or cover glass |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f12_ratio | focal length of surfaces 1 to 14 alone, divided by the focal length of the whole lens | position 1 | -4.49 |  | 0.055 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm changes its diameter with the zoom: 16.48 mm at the wide end, 22.56 mm at the long
  end. The surfaces behind it carry the numbers of the patent.
- The focal lengths are not printed for this example; those of the table are calculated.
- The ratio of focal lengths in the expected results is printed without its sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
