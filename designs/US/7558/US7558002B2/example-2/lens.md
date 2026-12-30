# Zoom projection lens, 14 elements, focal length 1 to 1.33, f/1.63 to 2.08

- lens: US7558002B2/example-2
- source: US7558002B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.33
- f_number: 1.63 to 2.08
- half_field_deg: 31 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 14 elements with spherical surfaces only. The focal length is 1 to 1.33 at f/1.63 to 2.08,
with a half field of 31 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d17 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.63 | 31 | 0.987 | 0.02 | 1.026 | 0.199 | 0.008 | -0.002067292 |
| 2 | 1.33 | 2.08 | 24 | 0.631 | 0.439 | 0.131 | 0.747 | 0.294 | -0.002749075 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.015 | 0.287 | 1.7859 / 44.2 | element 1 |
| 2 | 12.342 | 0.01 | air |  |
| 3 | 2.787 | 0.086 | 1.6968 / 55.5 | element 2 |
| 4 | 1.1 | 0.463 | air |  |
| 5 | -3.781 | 0.066 | 1.834 / 37.2 | element 3 |
| 6 | 1.946 | d6 | air |  |
| 7 | 33.756 | 0.071 | 1.84666 / 23.8 | element 4 |
| 8 | 1.738 | 0.409 | 1.834 / 37.2 | element 5 |
| 9 | -4.009 | 0.004 | air |  |
| 10 | 2.542 | 0.279 | 1.834 / 37.2 | element 6 |
| 11 | -10.074 | d11 | air |  |
| 12 | 1.752 | 0.057 | 1.713 / 53.9 | element 7 |
| 13 | 0.98 | 0.142 | air |  |
| 14 | 1.046 | 0.15 | 1.68893 / 31.1 | element 8 |
| 15 | 1.446 | d15 | air |  |
| 16 | 7.208 | 0.13 | 1.48749 / 70.2 | element 9 |
| 17 | -2.959 | d17 | air |  |
| 18 | 3.41 | 0.046 | 1.51742 / 52.4 | element 10 |
| 19 | 1.464 | 0.273 | air |  |
| 20 | -0.961 | 0.056 | 1.78472 / 25.7 | element 11 |
| 21 | 2.494 | 0.351 | 1.497 / 81.6 | element 12 |
| 22 | -1.24 | 0.01 | air |  |
| 23 | 9.216 | 0.306 | 1.6968 / 55.5 | element 13 |
| 24 | -1.798 | d24 | air |  |
| 25 | 2.586 | 0.27 | 1.7859 / 44.2 | element 14 |
| 26 | -15.044 | 0.513 | air |  |
| 27 | infinity | 1.321 | 1.51633 / 64.1 | glass block or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1.33 | mm | 0.00532 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
