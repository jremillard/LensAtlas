# Zoom lens, 20 elements, 8.215 to 47.356 mm, f/1.8

- lens: US3997244A/example
- source: US3997244A
- example: Example in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.215 to 47.356
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having well-compensated
distortion". It has 20 elements with spherical surfaces only. The focal length is 8.215 to 47.356 mm
at f/1.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d11 | d14 | d37 |
|---|---|---|---|---|---|
| 1 | 8.215 | 1.197 | 27.216 | 2.097 | 10.16966 |
| 2 | 29.119 | 20.213 | 4.851 | 5.446 | 10.16945 |
| 3 | 47.356 | 24.642 | 1.521 | 4.348 | 10.16878 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.78 | 1.6 | 1.92286 / 21.3 | element 1 |
| 2 | 43.9 | 2.4 | air |  |
| 3 | 46.98 | 9.4 | 1.618 / 63.4 | element 2 |
| 4 | -284.27 | 0.15 | air |  |
| 5 | 35.46 | 7 | 1.618 / 63.4 | element 3 |
| 6 | 153.35 | d6 | air |  |
| 7 | 360.3 | 0.65 | 1.883 / 41 | element 4 |
| 8 | 13.2 | 3.57 | air |  |
| 9 | -24.56 | 0.7 | 1.7865 / 50.2 | element 5 |
| 10 | 14.64 | 2.65 | 1.92286 / 21.3 | element 6 |
| 11 | 304.23 | d11 | air |  |
| 12 | -25.83 | 0.65 | 1.8061 / 40.8 | element 7 |
| 13 | 20.2 | 2 | 1.80518 / 25.4 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | -70.31 | 1.6 | 1.62041 / 60.3 | element 9 |
| 16 | -24.77 | 0.12 | air |  |
| 17 | 164.92 | 2.1 | 1.62041 / 60.3 | element 10 |
| 18 | -30.79 | 0.66 | air |  |
| 19 | -18.77 | 0.65 | 1.80518 / 25.4 | element 11 |
| 20 | -24 | 0.12 | air |  |
| 21 | 39.44 | 2.15 | 1.62041 / 60.3 | element 12 |
| 22 | -83.36 | 0.61 | air |  |
| 23 | -32.68 | 0.65 | 1.80518 / 25.4 | element 13 |
| 24 | -51.95 | 16.54 | air |  |
| 25 | 69.36 | 0.65 | 1.80518 / 25.4 | element 14 |
| 26 | 33.92 | 0.13 | air |  |
| 27 | 214.9 | 1.85 | 1.713 / 54 | element 15 |
| 28 | -42.85 | 0.15 | air |  |
| 29 | 41.82 | 0.65 | 1.80518 / 25.4 | element 16 |
| 30 | 25.93 | 0.29 | air |  |
| 31 | 34.51 | 2.1 | 1.713 / 54 | element 17 |
| 32 | -106.93 | 0.15 | air |  |
| 33 | 142.16 | 0.65 | 1.80518 / 25.4 | element 18 |
| 34 | 47.62 | 2.1 | 1.713 / 54 | element 19 |
| 35 | -102.98 | 3.2 | air |  |
| 36 | infinity | 16 | 1.51633 / 64.1 | element 20 |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.215 | mm | 0.26 | printed | Example in text.md |
| f_2 | focal length | position 2 | 29.119 | mm | 0.26 | printed | Example in text.md |
| f_3 | focal length | position 3 | 47.356 | mm | 0.26 | printed | Example in text.md |
| f_a | focal length of the second lens group | surfaces 7 to 11 | -10.4 | mm | 0.04 | printed | text.md, item 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are 0.5 % longer than the printed ones in all three positions; the
  back focus agrees.
- The printed back focus is 10.146 mm behind the prism, surface 37.
- The table was read by an AI from the text of the patent and traced before it was taken.
