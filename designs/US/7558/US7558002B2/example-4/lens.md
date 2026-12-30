# Zoom projection lens, 13 elements, focal length 1 to 1.33, f/1.63 to 2.28

- lens: US7558002B2/example-4
- source: US7558002B2
- example: Table 7 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 1.63 to 2.28
- half_field_deg: 31 to 24.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 13 elements with spherical surfaces only. The focal length is 1 to 1.33 at f/1.63 to 2.28,
with a half field of 31 degrees at the wide end. The last block of glass stands for the prism and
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

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.63 | 31 | 1.063 | 0.103 | 1.241 | 0.008 | 0.008 | 0.001335351 |
| 2 | 1.33 | 2.28 | 24.1 | 0.645 | 0.131 | 0.753 | 0.637 | 0.258 | 0.001138931 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.117 | 0.297 | 1.713 / 53.9 | element 1 |
| 2 | 18.423 | 0.01 | air |  |
| 3 | 2.578 | 0.086 | 1.6968 / 55.5 | element 2 |
| 4 | 1.06 | 0.471 | air |  |
| 5 | -3.294 | 0.066 | 1.834 / 37.2 | element 3 |
| 6 | 2.038 | d6 | air |  |
| 7 | 9.91 | 0.071 | 1.84666 / 23.8 | element 4 |
| 8 | 1.943 | 0.409 | 1.834 / 37.2 | element 5 |
| 9 | -3.001 | 0.017 | air |  |
| 10 | 1.887 | 0.225 | 1.834 / 37.2 | element 6 |
| 11 | 7.059 | d11 | air |  |
| 12 | 1.9 | 0.063 | 1.48749 / 70.2 | element 7 |
| 13 | 1.247 | d13 | air |  |
| 14 | 4.219 | 0.144 | 1.48749 / 70.2 | element 8 |
| 15 | -2.966 | d15 | air |  |
| 16 | 1.975 | 0.046 | 1.51823 / 59 | element 9 |
| 17 | 1.074 | 0.243 | air |  |
| 18 | -0.804 | 0.056 | 1.72825 / 28.5 | element 10 |
| 19 | 2.31 | 0.394 | 1.497 / 81.6 | element 11 |
| 20 | -1.147 | 0.01 | air |  |
| 21 | 6.411 | 0.363 | 1.62041 / 60.3 | element 12 |
| 22 | -1.713 | d22 | air |  |
| 23 | 3.322 | 0.258 | 1.713 / 53.9 | element 13 |
| 24 | -6.523 | 0.513 | air |  |
| 25 | infinity | 1.321 | 1.51633 / 64.1 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 1.33 | mm | 0.00532 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
