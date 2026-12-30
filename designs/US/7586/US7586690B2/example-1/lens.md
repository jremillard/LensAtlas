# Zoom projection lens, 17 elements, 21.25 to 42.49 mm

- lens: US7586690B2/example-1
- source: US7586690B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.25 to 42.49
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 17 elements with spherical surfaces only. The focal length is 21.25 to 42.49 mm. The last
block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: 16.96 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d9 | d14 | d18 | d22 | d29 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 21.25 | 28.51 | 32.17 | 2.8 | 1.5 | 0.5 | 26.3415 |
| 2 | 42.49 | 5.71 | 11.21 | 3.1 | 23.98 | 21.49 | 26.34599 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.87 | 8.18 | 1.713 / 53.9 | element 1 |
| 2 | 226.84 | 0.2 | air |  |
| 3 | 54.94 | 2.3 | 1.6779 / 55.3 | element 2 |
| 4 | 30.07 | 9.35 | air |  |
| 5 | 253.9 | 1.95 | 1.80518 / 25.4 | element 3 |
| 6 | 48.01 | 5.78 | air |  |
| 7 | -180.6 | 5.19 | 1.7725 / 49.6 | element 4 |
| 8 | -56.14 | 1.8 | 1.497 / 81.6 | element 5 |
| 9 | 49 | d9 | air |  |
| 10 | -368.01 | 1.6 | 1.713 / 53.9 | element 6 |
| 11 | 26.15 | 12.2 | 1.72047 / 34.7 | element 7 |
| 12 | -53.42 | 0.6 | air |  |
| 13 | -39.8 | 1.4 | 1.51742 / 52.4 | element 8 |
| 14 | -72.37 | d14 | air |  |
| 15 | infinity | 4 | air | stop |
| 16 | 63.85 | 9.81 | 1.497 / 81.6 | element 9 |
| 17 | -25.64 | 1.5 | 1.51633 / 64.1 | element 10 |
| 18 | -70.18 | d18 | air |  |
| 19 | -46.73 | 1.2 | 1.834 / 37.2 | element 11 |
| 20 | -79.18 | 0.2 | air |  |
| 21 | 273.76 | 3.79 | 1.48749 / 70.2 | element 12 |
| 22 | -49.01 | d22 | air |  |
| 23 | 58.83 | 1.2 | 1.80518 / 25.4 | element 13 |
| 24 | 34.1 | 5.29 | air |  |
| 25 | -21.47 | 1 | 1.83481 / 42.7 | element 14 |
| 26 | 87.3 | 8.14 | 1.51633 / 64.1 | element 15 |
| 27 | -27.01 | 0.2 | air |  |
| 28 | 245.42 | 8.29 | 1.58913 / 61.2 | element 16 |
| 29 | -34.68 | d29 | air |  |
| 30 | 75.91 | 4.43 | 1.58913 / 61.2 | element 17 |
| 31 | infinity | 12 | air |  |
| 32 | infinity | 31.7 | 1.51633 / 64.1 | glass block or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.25 | mm | 0.085 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 42.49 | mm | 0.17 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm changes its diameter with the zoom: 16.96 mm at the wide end, 22.91 mm at the long
  end. The surfaces behind it carry the numbers of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
