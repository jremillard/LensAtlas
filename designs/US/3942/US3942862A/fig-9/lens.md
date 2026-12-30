# Zoom lens, 23 elements, 1 to 4.756 mm

- lens: US3942862A/fig-9
- source: US3942862A
- example: Table of Fig. 9 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 4.756
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image stabilizing optical system having a
variable prism". It has 23 elements with spherical surfaces only. The focal length is 1 to 4.756 mm.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d18 | d25 | d42 |
|---|---|---|---|---|
| 1 | 1 | 0.21 | 5.689 | 1.484633 |
| 2 | 4.756 | 5.578 | 0.348 | 1.470673 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.156 | 0.359 | 1.6779 / 55.3 | element 1 |
| 2 | 5.689 | 1.759 | air |  |
| 3 | 16.869 | 0.287 | 1.62299 / 58.2 | element 2 |
| 4 | 6.049 | 1.34 | 1.76182 / 26.6 | element 3 |
| 5 | 9.291 | 4.333 | air |  |
| 6 | -9.68 | 0.316 | 1.76182 / 26.6 | element 4 |
| 7 | -18.921 | 0.024 | air |  |
| 8 | 32.203 | 1.32 | 1.60311 / 60.7 | element 5 |
| 9 | -8.811 | 0.08 | air |  |
| 10 | infinity | 0.319 | 1.64 / 60.2 | element 6 |
| 11 | 7.145 | 0.025 | air |  |
| 12 | 7.161 | 1.514 | 1.64 / 60.2 | element 7 |
| 13 | infinity | 2.55 | air |  |
| 14 | 14.81 | 0.191 | 1.71736 / 29.5 | element 8 |
| 15 | 5.05 | 1.004 | 1.6935 / 53.3 | element 9 |
| 16 | -61.185 | 0.016 | air |  |
| 17 | 9.65 | 0.319 | 1.62374 / 46.9 | element 10 |
| 18 | 22.518 | d18 | air |  |
| 19 | infinity | 0.115 | 1.63854 / 55.4 | element 11 |
| 20 | 5.334 | 0.167 | air |  |
| 21 | infinity | 0.115 | 1.63854 / 55.4 | element 12 |
| 22 | 5.928 | 0.271 | air |  |
| 23 | -5.928 | 0.076 | 1.67 / 51.6 | element 13 |
| 24 | 1.9 | 0.545 | 1.6727 / 32.1 | element 14 |
| 25 | -25.296 | d25 | air |  |
| 26 | -8.83 | 0.127 | 1.56833 / 56.2 | element 15 |
| 27 | 27.619 | 0.782 | air |  |
| 28 | 8.599 | 0.096 | 1.76182 / 26.6 | element 16 |
| 29 | 4.575 | 0.59 | 1.64 / 60.2 | element 17 |
| 30 | -7.247 | 0.159 | air |  |
| 31 | infinity | 1.753 | 1.63854 / 55.4 | element 18 |
| 32 | infinity | 0.877 | air |  |
| 33 | 2.994 | 0.319 | 1.7859 / 44.2 | element 19 |
| 34 | 36.797 | 1.222 | air |  |
| 35 | -3.229 | 1.484 | 1.80518 / 25.4 | element 20 |
| 36 | 3.229 | 0.449 | air |  |
| 37 | 29.2 | 0.387 | 1.691 / 54.8 | element 21 |
| 38 | -2.725 | 0.037 | air |  |
| 39 | 3.363 | 0.311 | 1.67 / 57.4 | element 22 |
| 40 | -25.568 | 0.229 | air |  |
| 41 | infinity | 1.084 | 1.63854 / 55.4 | element 23 |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_a | angular magnification of the front telescope | surfaces 1 to 9 | 0.64 |  | 0.004 | printed | text.md, equation (3): M = N - 1, with N = 1.64 of the stabilizer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal lengths. The two values are calculated from the table; the lens is
  evidently scaled to a shortest focal length of 1.
- Image stabilizer: the plano-concave and the plano-convex lens (surfaces 10 to 13) stay parallel to
  the line of sight or to the camera when it shakes. The lens is given here in its centered
  position.
- Surfaces 31, 32 and 41, 42 are glass blocks (beam splitter or cover glass; the text does not say
  which).
- The table was read by an AI from the text of the patent and traced before it was taken.
