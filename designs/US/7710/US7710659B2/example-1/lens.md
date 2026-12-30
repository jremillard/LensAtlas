# Zoom projection lens, 9 elements, focal length 1 to 1.21

- lens: US7710659B2/example-1
- source: US7710659B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2101
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 9 elements and 3 aspheric surfaces. The focal length is 1 to 1.21, with a half field of 29
degrees at the wide end. The last block of glass stands for the prism and the cover glass of the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d3 | d5 | d8 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 29 | 0.893 | 0.545 | 0.294 | 0.042 | 0.2395083 |
| 2 | 1.1396 | not given | 0.739 | 0.249 | 0.585 | 0.243 | 0.2298081 |
| 3 | 1.2101 | not given | 0.672 | 0.085 | 0.736 | 0.323 | 0.2277636 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.633 | 0.072 | 1.58913 / 61.1 | element 1 |
| 2 | 0.917 | 0.008 | 1.52771 / 41.8 | thin plastic layer |
| 3 | 0.807 | d3 | air | asphere |
| 4 | 1.412 | 0.226 | 1.834 / 37.2 | element 2 |
| 5 | 137.172 | d5 | air |  |
| 6 | 1.749 | 0.142 | 1.82 / 46 | element 3 |
| 7 | 106.407 | 0.053 | 1.65834 / 33 | element 4 |
| 8 | 1.931 | d8 | air |  |
| 9 | -1.402 | 0.08 | 1.68893 / 31.1 | element 5, asphere |
| 10 | -2.783 | 0.117 | air | asphere |
| 11 | -0.705 | 0.058 | 1.80517 / 25.4 | element 6 |
| 12 | 1.917 | 0.323 | 1.74657 / 53.4 | element 7 |
| 13 | -1.111 | 0.011 | air |  |
| 14 | 41.675 | 0.341 | 1.497 / 81.5 | element 8 |
| 15 | -1.238 | d15 | air |  |
| 16 | 3.588 | 0.259 | 1.81999 / 33.5 | element 9 |
| 17 | -3.411 | 0.2 | air |  |
| 18 | infinity | 1.241 | 1.51633 / 64.1 | glass block or cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.525E-03 | 2.307E-01 | -3.545E+00 | 1.462E+01 | -3.331E+01 | 4.018E+01 | -2.277E+01 | 3.131E+00 |
| 9 | 0 | 0 | 2.348E+00 | 0 | -8.894E+00 | 0 | 2.169E+01 | 0 | -4.774E+01 |
| 10 | 0 | 0 | 2.517E+00 | 0 | -6.427E+00 | 0 | 9.7E+00 | 0 | -1.779E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The F-number is not given as a number.
- The field is given for the wide end only.
- The table prints zoom ratios, 1.13 and 1.2, not focal lengths. The focal lengths of positions 2
  and 3 in the table are calculated; they are 1.14 and 1.21 in examples 1 to 3 and 1.13 and 1.2 in
  example 4.
- Surface 6 is next to the place where the chief rays cross the axis at the first position, when the
  light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
