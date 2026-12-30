# Zoom projection lens, 15 elements, focal length 1 to 1.315

- lens: US7715111B2/example-4
- source: US7715111B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.3152
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 15 elements with spherical surfaces only. The focal length is 1 to 1.315. The last block of
glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d13 | d17 | d19 | d26 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.625 | 0.01 | 0.655 | 0.01 | 0.01 | 0.0005949534 |
| 2 | 1.3152 | 0.268 | 0.194 | 0.019 | 0.569 | 0.258 | 0.001121083 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.74 | 0.268 | 1.6516 / 58.5 | element 1 |
| 2 | 16.367 | 0.019 | air |  |
| 3 | 1.935 | 0.106 | 1.4875 / 70.2 | element 2 |
| 4 | 0.994 | 0.326 | air |  |
| 5 | 114.588 | 0.058 | 1.497 / 81.5 | element 3 |
| 6 | 1.085 | 0.367 | air |  |
| 7 | -1.357 | 0.086 | 1.4875 / 70.2 | element 4 |
| 8 | -6.598 | d8 | air |  |
| 9 | -14.637 | 0.086 | 1.8061 / 33.3 | element 5 |
| 10 | 1.226 | 0.343 | 1.6968 / 55.5 | element 6 |
| 11 | -2.277 | 0.004 | air |  |
| 12 | 1.825 | 0.185 | 1.7725 / 49.6 | element 7 |
| 13 | -14.505 | d13 | air |  |
| 14 | 1.128 | 0.289 | 1.5481 / 45.8 | element 8 |
| 15 | -1.484 | 0.044 | 1.5174 / 52.4 | element 9 |
| 16 | 0.848 | 0.211 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 5.429 | 0.071 | 1.4875 / 70.2 | element 10 |
| 19 | -3.599 | d19 | air |  |
| 20 | 2.409 | 0.048 | 1.5182 / 58.9 | element 11 |
| 21 | 1.084 | 0.193 | air |  |
| 22 | -0.662 | 0.067 | 1.7174 / 29.5 | element 12 |
| 23 | 2.055 | 0.228 | 1.497 / 81.5 | element 13 |
| 24 | -0.998 | 0.004 | air |  |
| 25 | 6.503 | 0.226 | 1.618 / 63.3 | element 14 |
| 26 | -1.286 | d26 | air |  |
| 27 | 2.144 | 0.2 | 1.8061 / 40.9 | element 15 |
| 28 | -7.217 | 0.432 | air |  |
| 29 | infinity | 0.907 | 1.5163 / 64.1 | glass block or cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field are not given in the text.
- The focal length of the long end is not printed; it is calculated.
- The patent calls surface 17 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
