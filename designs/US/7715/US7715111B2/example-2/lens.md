# Zoom projection lens, 15 elements, focal length 1 to 1.921

- lens: US7715111B2/example-2
- source: US7715111B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.9205
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 15 elements with spherical surfaces only. The focal length is 1 to 1.921. The last block of
glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d13 | d17 | d19 | d26 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.891 | 0.134 | 0.621 | 0.065 | 0.005 | 0.002730039 |
| 2 | 1.9205 | 0.063 | 0.241 | 0.371 | 0.364 | 0.678 | 0.002662605 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02 | 0.157 | 1.801 / 35 | element 1 |
| 2 | 14.565 | 0.152 | air |  |
| 3 | 2.121 | 0.053 | 1.4875 / 70.2 | element 2 |
| 4 | 1.188 | 0.131 | air |  |
| 5 | -26.25 | 0.04 | 1.4875 / 70.2 | element 3 |
| 6 | 0.868 | 0.198 | air |  |
| 7 | -1.633 | 0.036 | 1.5317 / 48.8 | element 4 |
| 8 | 10.043 | d8 | air |  |
| 9 | 1.892 | 0.054 | 1.8052 / 25.4 | element 5 |
| 10 | 1.002 | 0.161 | 1.497 | element 6 |
| 11 | -1.968 | 0.003 | air |  |
| 12 | 0.938 | 0.082 | 1.7995 / 42.2 | element 7 |
| 13 | 2.05 | d13 | air |  |
| 14 | 0.922 | 0.108 | 1.5163 / 64.1 | element 8 |
| 15 | infinity | 0.018 | air |  |
| 16 | infinity | 0.029 | 1.4875 / 70.2 | element 9 |
| 17 | 0.663 | d17 | air |  |
| 18 | 0.887 | 0.071 | 1.5891 / 61.1 | element 10 |
| 19 | -16.482 | d19 | air |  |
| 20 | -6.062 | 0.025 | 1.6398 / 34.5 | element 11 |
| 21 | 0.766 | 0.131 | air |  |
| 22 | -0.461 | 0.029 | 1.6477 / 33.8 | element 12 |
| 23 | 1.552 | 0.193 | 1.497 / 81.5 | element 13 |
| 24 | -0.594 | 0.003 | air |  |
| 25 | 2.425 | 0.107 | 1.8 / 29.9 | element 14 |
| 26 | -2.425 | d26 | air |  |
| 27 | 2.037 | 0.099 | 1.7859 / 44.2 | element 15 |
| 28 | -5.577 | 0.28 | air |  |
| 29 | infinity | 0.732 | 1.5163 / 64.1 | glass block or cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field are not given in the text.
- The focal length of the long end is not printed; it is calculated.
- Surface 15 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
