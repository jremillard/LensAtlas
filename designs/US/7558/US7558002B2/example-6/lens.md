# Zoom projection lens, 24 elements, focal length 1 to 1.33, f/1.63 to 2.3

- lens: US7558002B2/example-6
- source: US7558002B2
- example: Table 11 in text.md
- type: zoom projection lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 1.63 to 2.3
- half_field_deg: 31 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 24 elements with spherical surfaces only. The focal length is 1 to 1.33 at f/1.63 to 2.3,
with a half field of 31 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.63 | 31 | 0.623 | 0.377 | 1.047 | 0.009 | 0.033 | 0.0004176984 |
| 2 | 1.33 | 2.3 | 24 | 0.291 | 0.319 | 0.568 | 0.802 | 0.107 | 0.00166995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.703 | 0.31 | 1.7859 / 44.2 | element 1 |
| 2 | 10.494 | 0.01 | 1 | element 2 |
| 3 | 2.088 | 0.086 | 1.713 / 53.9 | element 3 |
| 4 | 0.916 | 0.519 | 1 | element 4 |
| 5 | -2.439 | 0.066 | 1.80518 / 25.4 | element 5 |
| 6 | 1.991 | d6 | 1 | element 6 |
| 7 | -6.118 | 0.374 | 1.834 / 37.2 | element 7 |
| 8 | -1.874 | 0.012 | 1 | element 8 |
| 9 | 2.74 | 0.179 | 1.84666 / 23.8 | element 9 |
| 10 | 8.981 | d10 | 1 | element 10 |
| 11 | -2.745 | 0.059 | 1.56883 / 56.3 | element 11 |
| 12 | 1.756 | 0.262 | 1.6968 / 55.5 | element 12 |
| 13 | -2.51 | d13 | 1 | element 13 |
| 14 | 46.375 | 0.131 | 1.62041 / 60.3 | element 14 |
| 15 | -2.641 | d15 | 1 | element 15 |
| 16 | 1.574 | 0.046 | 1.62004 / 36.3 | element 16 |
| 17 | 1.076 | 0.24 | 1 | element 17 |
| 18 | -0.867 | 0.056 | 1.84666 / 23.8 | element 18 |
| 19 | 2.16 | 0.351 | 1.62041 / 60.3 | element 19 |
| 20 | -1.28 | 0.01 | 1 | element 20 |
| 21 | 5.385 | 0.374 | 1.58913 / 61.2 | element 21 |
| 22 | -1.605 | d22 | 1 | element 22 |
| 23 | 3.141 | 0.245 | 1.80518 / 25.4 | element 23 |
| 24 | -12.409 | 0.49 | 1 | element 24 |
| 25 | infinity | 1.357 | 1.51633 / 64.1 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 11 in text.md |
| f_2 | focal length | position 2 | 1.33 | mm | 0.00532 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
