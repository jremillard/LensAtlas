# Zoom projection lens, 15 elements, focal length 1 to 1.315

- lens: US7715111B2/example-3
- source: US7715111B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.3151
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
- Stop: surface 18.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d13 | d18 | d20 | d27 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.521 | 0.01 | 0.626 | 0.096 | 0.01 | -0.0008647826 |
| 2 | 1.3151 | 0.17 | 0.2 | 0.019 | 0.584 | 0.289 | -0.001127858 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.742 | 0.267 | 1.713 / 53.9 | element 1 |
| 2 | 14.859 | 0.019 | air |  |
| 3 | 2.397 | 0.106 | 1.4875 / 70.2 | element 2 |
| 4 | 0.999 | 0.335 | air |  |
| 5 | 352.04 | 0.058 | 1.497 / 81.5 | element 3 |
| 6 | 1.18 | 0.379 | air |  |
| 7 | -1.277 | 0.086 | 1.4875 / 70.2 | element 4 |
| 8 | -5.934 | d8 | air |  |
| 9 | -19.078 | 0.086 | 1.8061 / 33.3 | element 5 |
| 10 | 1.191 | 0.389 | 1.6779 / 55.3 | element 6 |
| 11 | -2.092 | 0.004 | air |  |
| 12 | 1.881 | 0.165 | 1.7725 / 49.6 | element 7 |
| 13 | 52.34 | d13 | air |  |
| 14 | 1.1 | 0.242 | 1.67 / 39.3 | element 8 |
| 15 | -9.21 | 0.031 | air |  |
| 16 | -12.627 | 0.044 | 1.5814 / 40.7 | element 9 |
| 17 | 0.824 | 0.211 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 3.397 | 0.081 | 1.5163 / 64.1 | element 10 |
| 20 | -3.797 | d20 | air |  |
| 21 | 2.902 | 0.058 | 1.4875 / 70.2 | element 11 |
| 22 | 1.075 | 0.187 | air |  |
| 23 | -0.659 | 0.046 | 1.7174 / 29.5 | element 12 |
| 24 | 2.077 | 0.217 | 1.497 / 81.5 | element 13 |
| 25 | -0.953 | 0.043 | air |  |
| 26 | 6.819 | 0.224 | 1.618 / 63.3 | element 14 |
| 27 | -1.274 | d27 | air |  |
| 28 | 2.056 | 0.2 | 1.8061 / 40.9 | element 15 |
| 29 | -8.577 | 0.393 | air |  |
| 30 | infinity | 0.908 | 1.5163 / 64.1 | glass block or cover glass |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field are not given in the text.
- The focal length of the long end is not printed; it is calculated.
- The patent calls surface 18 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
