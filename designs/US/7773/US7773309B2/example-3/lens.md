# Zoom projection lens, 14 elements, focal length 1 to 1.37

- lens: US7773309B2/example-3
- source: US7773309B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.37
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 14 elements with spherical surfaces only. The focal length is 1 to 1.37. The last block of
glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d13 | d17 | d24 | d28 |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.88194 | 1.39141 | 0.02476 | 0.00758 | -0.01131043 |
| 2 | 1.22 | 0.57099 | 1.10089 | 0.49819 | 0.1356 | -0.01684613 |
| 3 | 1.37 | 0.42236 | 0.89813 | 0.84488 | 0.14037 | -0.02140289 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5051 | 0.34662 | 1.77621 / 49.4 | element 1 |
| 2 | 7.0074 | 0.00505 | air |  |
| 3 | 2.2603 | 0.09095 | 1.48915 / 70 | element 2 |
| 4 | 1.1202 | 0.3418 | air |  |
| 5 | 4.1587 | 0.07327 | 1.48915 / 70 | element 3 |
| 6 | 1.1694 | 0.40987 | air |  |
| 7 | -2.1776 | 0.07579 | 1.48915 / 70 | element 4 |
| 8 | 2.1776 | d8 | air |  |
| 9 | -3.8907 | 0.07074 | 1.79173 / 26.1 | element 5 |
| 10 | 2.2032 | 0.32969 | 1.80811 / 46.3 | element 6 |
| 11 | -2.2032 | 0.17003 | air |  |
| 12 | 2.0884 | 0.1675 | 1.81184 / 33 | element 7 |
| 13 | 30.8041 | d13 | air |  |
| 14 | 13.9745 | 0.26325 | 1.51825 / 63.9 | element 8 |
| 15 | -1.5714 | 0.00341 | air |  |
| 16 | -1.4812 | 0.04042 | 1.81264 / 25.2 | element 9 |
| 17 | -2.0803 | d17 | air |  |
| 18 | 1.6201 | 0.04548 | 1.48915 / 70 | element 10 |
| 19 | 1.0396 | 0.21964 | air |  |
| 20 | -0.7644 | 0.04926 | 1.65222 / 33.5 | element 11 |
| 21 | 1.9706 | 0.31479 | 1.49846 / 81.2 | element 12 |
| 22 | -1 | 0.05129 | air |  |
| 23 | 3.8879 | 0.18518 | 1.74795 / 44.5 | element 13 |
| 24 | -3.8879 | d24 | air |  |
| 25 | 4.0096 | 0.21575 | 1.65425 / 58.3 | element 14 |
| 26 | -3.0177 | 0.45736 | air |  |
| 27 | infinity | 1.19498 | 1.51825 / 63.9 | glass block or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1.22 | mm | 0.0053 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 1.37 | mm | 0.00548 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field are not given in the text.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
