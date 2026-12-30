# Zoom projection lens, 17 elements, 21.26 to 42.51 mm

- lens: US7586690B2/example-2
- source: US7586690B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.258 to 42.513
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 17 elements with spherical surfaces only. The focal length is 21.26 to 42.51 mm. The last
block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: 17.26 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d9 | d14 | d17 | d22 | d29 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 21.258 | 28.99 | 34.81 | 3.16 | 1.5 | 0.5 | 26.31635 |
| 2 | 42.513 | 5.98 | 14.17 | 4.19 | 23.75 | 20.87 | 26.31073 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.29 | 8.24 | 1.713 / 53.9 | element 1 |
| 2 | 213.03 | 0.2 | air |  |
| 3 | 52.85 | 2.3 | 1.6779 / 55.3 | element 2 |
| 4 | 29.73 | 9.43 | air |  |
| 5 | 241.39 | 1.95 | 1.80518 / 25.4 | element 3 |
| 6 | 45.71 | 5.94 | air |  |
| 7 | -182.3 | 6.67 | 1.7725 / 49.6 | element 4 |
| 8 | -55.98 | 1.8 | 1.497 / 81.6 | element 5 |
| 9 | 48.14 | d9 | air |  |
| 10 | -279.63 | 1.6 | 1.713 / 53.9 | element 6 |
| 11 | 27.76 | 9.1 | 1.72047 / 34.7 | element 7 |
| 12 | -51.18 | 0.53 | air |  |
| 13 | -39.78 | 1.4 | 1.51742 / 52.4 | element 8 |
| 14 | -70.16 | d14 | air |  |
| 15 | infinity | 4 | air | stop |
| 16 | 61.92 | 4.32 | 1.51633 / 64.1 | element 9 |
| 17 | -88.72 | d17 | air |  |
| 18 | -44.68 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | -72.79 | 0.2 | air |  |
| 20 | 273.97 | 1.5 | 1.51633 / 64.1 | element 11 |
| 21 | 22.13 | 7.66 | 1.497 / 81.6 | element 12 |
| 22 | -45.12 | d22 | air |  |
| 23 | 52.88 | 1.2 | 1.80518 / 25.4 | element 13 |
| 24 | 32.18 | 5.51 | air |  |
| 25 | -22.19 | 1 | 1.83481 / 42.7 | element 14 |
| 26 | 80.31 | 8.06 | 1.51633 / 64.1 | element 15 |
| 27 | -28.75 | 0.2 | air |  |
| 28 | 216.57 | 8.48 | 1.58913 / 61.2 | element 16 |
| 29 | -34.85 | d29 | air |  |
| 30 | 76.11 | 4.47 | 1.58913 / 61.2 | element 17 |
| 31 | infinity | 12 | air |  |
| 32 | infinity | 31.7 | 1.51633 / 64.1 | glass block or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f12_ratio | focal length of surfaces 1 to 14 alone, divided by the focal length of the whole lens | position 1 | -3.67 |  | 0.045 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm changes its diameter with the zoom: 17.26 mm at the wide end, 23.5 mm at the long
  end. The surfaces behind it carry the numbers of the patent.
- The focal lengths are not printed for this example; those of the table are calculated.
- The ratio of focal lengths in the expected results is printed without its sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
