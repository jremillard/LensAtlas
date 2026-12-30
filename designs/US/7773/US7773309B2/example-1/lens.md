# Zoom projection lens, 12 elements, focal length 1 to 1.32

- lens: US7773309B2/example-1
- source: US7773309B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.32
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 12 elements with spherical surfaces only. The focal length is 1 to 1.32. The last block of
glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d11 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.59068 | 0.65322 | 0.19276 | 0.00578 | -0.01187852 |
| 2 | 1.2 | 0.36137 | 0.53799 | 0.33274 | 0.21033 | -0.0172271 |
| 3 | 1.32 | 0.26026 | 0.46787 | 0.41882 | 0.29548 | -0.02077051 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6655 | 0.21342 | 1.80642 / 34.7 | element 1 |
| 2 | 9.447 | 0.04601 | air |  |
| 3 | 3.1949 | 0.06172 | 1.51872 / 64 | element 2 |
| 4 | 0.7337 | 0.31992 | air |  |
| 5 | -1.9943 | 0.04448 | 1.59143 / 60.9 | element 3 |
| 6 | 1.614 | d6 | air |  |
| 7 | -2.4975 | 0.04214 | 1.81264 / 25.2 | element 4 |
| 8 | 1.0664 | 0.25524 | 1.72794 / 37.7 | element 5 |
| 9 | -1.4846 | 0.00376 | air |  |
| 10 | 1.109 | 0.13524 | 1.81078 / 40.7 | element 6 |
| 11 | 8.9716 | d11 | air |  |
| 12 | 1.6931 | 0.06791 | 1.48915 / 70 | element 7 |
| 13 | -8.9956 | d13 | air |  |
| 14 | 2.8153 | 0.02743 | 1.48915 / 70 | element 8 |
| 15 | 0.8122 | 0.18567 | air |  |
| 16 | -0.4864 | 0.03705 | 1.76167 / 27.3 | element 9 |
| 17 | 1.7586 | 0.22132 | 1.48915 / 70 | element 10 |
| 18 | -0.7059 | 0.02796 | air |  |
| 19 | 6.9657 | 0.21871 | 1.62287 / 60 | element 11 |
| 20 | -1.0135 | d20 | air |  |
| 21 | 1.8403 | 0.14846 | 1.80634 / 30.1 | element 12 |
| 22 | -10.7211 | 0.34936 | air |  |
| 23 | infinity | 0.91801 | 1.51825 / 63.9 | glass block or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.0048 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 1.32 | mm | 0.00528 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field are not given in the text.
- Surface 11 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
