# Zoom projection lens, 9 elements, focal length 1 to 1.2

- lens: US7710659B2/example-4
- source: US7710659B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1997
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 9 elements and 3 aspheric surfaces. The focal length is 1 to 1.2, with a half field of 29.1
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
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d3 | d5 | d8 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 29.1 | 0.878 | 0.531 | 0.294 | 0.051 | 0.2517801 |
| 2 | 1.1295 | not given | 0.73 | 0.391 | 0.437 | 0.196 | 0.2461508 |
| 3 | 1.1997 | not given | 0.665 | 0.313 | 0.514 | 0.262 | 0.2438951 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.813 | 0.072 | 1.58913 / 61.1 | element 1 |
| 2 | 0.907 | 0.008 | 1.52771 / 41.8 | thin plastic layer |
| 3 | 0.793 | d3 | air | asphere |
| 4 | 1.575 | 0.196 | 1.834 / 37.2 | element 2 |
| 5 | -47.878 | d5 | air |  |
| 6 | 1.962 | 0.264 | 1.834 / 37.2 | element 3 |
| 7 | -1.56 | 0.064 | 1.80517 / 25.4 | element 4 |
| 8 | 6.194 | d8 | air |  |
| 9 | -3.523 | 0.08 | 1.80348 / 40.4 | element 5, asphere |
| 10 | 3.887 | 0.175 | air | asphere |
| 11 | -0.835 | 0.058 | 1.75519 / 27.5 | element 6 |
| 12 | 1.889 | 0.344 | 1.618 / 63.3 | element 7 |
| 13 | -1.103 | 0.011 | air |  |
| 14 | 10.07 | 0.351 | 1.497 / 81.5 | element 8 |
| 15 | -1.206 | d15 | air |  |
| 16 | 4.034 | 0.222 | 1.834 / 37.2 | element 9 |
| 17 | -4.034 | 0.2 | air |  |
| 18 | infinity | 1.244 | 1.51633 / 64.1 | glass block or cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.538E-02 | 7.446E-01 | -6.281E+00 | 2.105E+01 | -4.043E+01 | 4.181E+01 | -1.952E+01 | 9.295E-01 |
| 9 | 0 | 0 | 1.214E+00 | 0 | -8.858E+00 | 0 | 3.061E+01 | 0 | -5.822E+01 |
| 10 | 0 | 0 | 1.561E+00 | 0 | -8.429E+00 | 0 | 2.914E+01 | 0 | -5.739E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The F-number is not given as a number.
- The field is given for the wide end only.
- The table prints zoom ratios, 1.13 and 1.2, not focal lengths. The focal lengths of positions 2
  and 3 in the table are calculated; they are 1.14 and 1.21 in examples 1 to 3 and 1.13 and 1.2 in
  example 4.
- Surface 3, A10: the patent prints 9.295E-00, used is 9.295E-01. With the printed value the rays
  are nowhere near a focus; with the corrected one they are sharp over the whole field.
- Surface 7 is next to the place where the chief rays cross the axis at the first position, when the
  light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
