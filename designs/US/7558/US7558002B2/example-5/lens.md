# Zoom projection lens, 14 elements, focal length 1 to 1.33, f/1.63 to 2.11

- lens: US7558002B2/example-5
- source: US7558002B2
- example: Table 9 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 1.63 to 2.11
- half_field_deg: 27.5 to 21.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 14 elements with spherical surfaces only. The focal length is 1 to 1.33 at f/1.63 to 2.11,
with a half field of 27.5 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.63 | 27.5 | 1.006 | 0.095 | 0.758 | 0.017 | 0.012 | -0.002274476 |
| 2 | 1.33 | 2.11 | 21.2 | 0.576 | 0.328 | 0.373 | 0.277 | 0.332 | -0.002060085 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.169 | 0.268 | 1.713 / 53.9 | element 1 |
| 2 | 11.849 | 0.01 | air |  |
| 3 | 2.256 | 0.069 | 1.618 / 63.4 | element 2 |
| 4 | 0.883 | 0.398 | air |  |
| 5 | -3.086 | 0.054 | 1.6968 / 55.5 | element 3 |
| 6 | 1.715 | d6 | air |  |
| 7 | -10.242 | 0.058 | 1.84666 / 23.8 | element 4 |
| 8 | 1.275 | 0.364 | 1.68893 / 31.1 | element 5 |
| 9 | -3.122 | 0.007 | air |  |
| 10 | 1.825 | 0.238 | 1.7725 / 49.6 | element 6 |
| 11 | -5.172 | d11 | air |  |
| 12 | 0.969 | 0.073 | 1.83481 / 42.7 | element 7 |
| 13 | 0.674 | 0.239 | 1.62004 / 36.3 | element 8 |
| 14 | 0.869 | d14 | air |  |
| 15 | 2.701 | 0.111 | 1.7725 / 49.6 | element 9 |
| 16 | -5.311 | d16 | air |  |
| 17 | 2.574 | 0.037 | 1.48749 / 70.4 | element 10 |
| 18 | 0.988 | 0.252 | air |  |
| 19 | -0.745 | 0.046 | 1.78472 / 25.7 | element 11 |
| 20 | 2.449 | 0.301 | 1.497 / 81.6 | element 12 |
| 21 | -1.198 | 0.01 | air |  |
| 22 | 23.665 | 0.293 | 1.618 / 63.4 | element 13 |
| 23 | -1.35 | d23 | air |  |
| 24 | 2.106 | 0.237 | 1.83481 / 42.7 | element 14 |
| 25 | -11.936 | 0.395 | air |  |
| 26 | infinity | 1.058 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 1.33 | mm | 0.00532 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
