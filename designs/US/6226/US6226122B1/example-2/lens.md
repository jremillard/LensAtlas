# Zoom binocular, numerical example 2, 5.33 to 15.18 times

- lens: US6226122B1/example-2
- source: US6226122B1
- example: Numerical Example 2, in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere
- materials: index and Abbe number
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of zoom binoculars by Canon: objective, moving lenses, prism and eyepiece. The
prism that turns the picture upright is listed as one plane block of glass, so the light path is
unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 22, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d3 | d6 | d11 |
|---|---|---|---|---|
| 1 | 5.33 | 25.37 | 65.47 | 8.67 |
| 2 | 9.3 | 50.92 | 30.56 | 18.03 |
| 3 | 15.18 | 76.47 | 1.62 | 21.42 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.526 | 5.98 | 1.51633 / 64.2 | element 1 |
| 2 | -78.491 | 1.9 | 1.60342 / 38 | element 2 |
| 3 | -348.351 | d3 | air |  |
| 4 | -89.765 | 1.2 | 1.72342 / 38 | element 3 |
| 5 | 23.994 | 4.43 | 1.84666 / 23.8 | element 4 |
| 6 | 60.816 | d6 | air |  |
| 7 | 54.304 | 4.05 | 1.72342 / 38 | element 5 |
| 8 | -214.784 | 3.48 | air |  |
| 9 | 28.962 | 2 | 1.84666 / 23.8 | element 6 |
| 10 | 17.74 | 5.69 | 1.48749 / 70.2 | element 7 |
| 11 | 48.67 | d11 | air |  |
| 12 | infinity | 80 | 1.56883 / 56.3 | erecting prism, unfolded |
| 13 | infinity | 19.25 | air |  |
| 14 | -30.945 | 1 | 1.84666 / 23.8 | element 8 |
| 15 | 26.111 | 0.15 | air |  |
| 16 | 25.422 | 6.21 | 1.60311 / 60.7 | element 9 |
| 17 | -11.619 | 0.2 | air |  |
| 18 | 24.49 | 3.55 | 1.60311 / 60.7 | element 10 |
| 19 | -123.371 | 0.2 | air |  |
| 20 | 11.207 | 3.29 | 1.60311 / 60.7 | element 11 |
| 21 | 17.951 | 10 | air |  |
| 22 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 5.33 |  | 0.01 | printed | text, data of the example |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 9.3 |  | 0.01 | printed | text, data of the example |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 15.18 |  | 0.01 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves parallel within 0.1 dioptres at all three positions.
- The eye point is printed 10 mm behind the last lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
