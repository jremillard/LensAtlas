# Zoom projection lens, 15 elements, focal length 1 to 1.316

- lens: US7715111B2/example-1
- source: US7715111B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.3164
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 15 elements with spherical surfaces only. The focal length is 1 to 1.316. The last block of
glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d13 | d17 | d19 | d26 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.412 | 0.006 | 0.838 | 0.019 | 0.006 | 0.0004453483 |
| 2 | 1.3164 | 0.099 | 0.237 | 0.146 | 0.593 | 0.207 | -0.0002997574 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.787 | 0.225 | 1.8061 / 40.9 | element 1 |
| 2 | 5.808 | 0.004 | air |  |
| 3 | 2.013 | 0.062 | 1.4875 / 70.2 | element 2 |
| 4 | 0.879 | 0.273 | air |  |
| 5 | 7.377 | 0.054 | 1.4875 / 70.2 | element 3 |
| 6 | 0.994 | 0.319 | air |  |
| 7 | -1.36 | 0.059 | 1.5317 / 48.8 | element 4 |
| 8 | -10.868 | d8 | air |  |
| 9 | -4.403 | 0.056 | 1.8052 / 25.4 | element 5 |
| 10 | 1.196 | 0.335 | 1.7015 / 41.2 | element 6 |
| 11 | -1.804 | 0.004 | air |  |
| 12 | 1.501 | 0.176 | 1.7725 / 49.6 | element 7 |
| 13 | -32.623 | d13 | air |  |
| 14 | 1.034 | 0.175 | 1.7283 / 28.5 | element 8 |
| 15 | infinity | 0.027 | air |  |
| 16 | infinity | 0.04 | 1.6889 / 31.1 | element 9 |
| 17 | 0.828 | d17 | air |  |
| 18 | 5.638 | 0.048 | 1.6204 / 60.3 | element 10 |
| 19 | -5.638 | d19 | air |  |
| 20 | 3.348 | 0.032 | 1.4875 / 70.2 | element 11 |
| 21 | 1.183 | 0.156 | air |  |
| 22 | -0.596 | 0.041 | 1.7174 / 29.5 | element 12 |
| 23 | 2.262 | 0.227 | 1.497 / 81.5 | element 13 |
| 24 | -0.843 | 0.004 | air |  |
| 25 | 10.591 | 0.181 | 1.713 / 53.9 | element 14 |
| 26 | -1.296 | d26 | air |  |
| 27 | 1.75 | 0.165 | 1.7859 / 44.2 | element 15 |
| 28 | -8.02 | 0.346 | air |  |
| 29 | infinity | 0.907 | 1.5163 / 64.1 | glass block or cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field are not given in the text.
- The focal length of the long end is not printed; it is calculated.
- Surface 18 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
