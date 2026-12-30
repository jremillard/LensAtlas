# Zoom projection lens, 14 elements, focal length 1 to 1.3, f/1.52 to 2.11

- lens: US7558002B2/example-7
- source: US7558002B2
- example: Table 13 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.3
- f_number: 1.52 to 2.11
- half_field_deg: 27.3 to 21.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 14 elements with spherical surfaces only. The focal length is 1 to 1.3 at f/1.52 to 2.11,
with a half field of 27.3 degrees at the wide end. The last block of glass stands for the prism and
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
| 1 | 1 | 1.52 | 27.3 | 0.786 | 0.094 | 1.005 | 0.01 | 0.015 | -0.0008044215 |
| 2 | 1.3 | 2.11 | 21.5 | 0.432 | 0.357 | 0.343 | 0.541 | 0.236 | -0.0005174406 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.14 | 0.327 | 1.7725 / 49.6 | element 1 |
| 2 | 7.509 | 0.01 | air |  |
| 3 | 2.097 | 0.069 | 1.6968 / 55.5 | element 2 |
| 4 | 0.863 | 0.452 | air |  |
| 5 | -2.262 | 0.053 | 1.62041 / 60.3 | element 3 |
| 6 | 1.784 | d6 | air |  |
| 7 | -5.232 | 0.057 | 1.84666 / 23.8 | element 4 |
| 8 | 1.423 | 0.361 | 1.7495 / 35.3 | element 5 |
| 9 | -2.68 | 0.007 | air |  |
| 10 | 2.273 | 0.238 | 1.83481 / 42.7 | element 6 |
| 11 | -4.178 | d11 | air |  |
| 12 | 1.257 | 0.072 | 1.6968 / 55.5 | element 7 |
| 13 | 0.878 | 0.143 | 1.68893 / 31.1 | element 8 |
| 14 | 1.112 | d14 | air |  |
| 15 | 55.924 | 0.086 | 1.6968 / 55.5 | element 9 |
| 16 | -2.995 | d16 | air |  |
| 17 | 1.493 | 0.049 | 1.51742 / 52.4 | element 10 |
| 18 | 1.021 | 0.195 | air |  |
| 19 | -0.745 | 0.046 | 1.80518 / 25.4 | element 11 |
| 20 | 2.525 | 0.283 | 1.43875 / 95 | element 12 |
| 21 | -1.089 | 0.01 | air |  |
| 22 | 12.856 | 0.32 | 1.6968 / 55.5 | element 13 |
| 23 | -1.29 | d23 | air |  |
| 24 | 1.995 | 0.238 | 1.834 / 37.2 | element 14 |
| 25 | infinity | 0.42 | air |  |
| 26 | infinity | 1.051 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 13 in text.md |
| f_2 | focal length | position 2 | 1.3 | mm | 0.0052 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
