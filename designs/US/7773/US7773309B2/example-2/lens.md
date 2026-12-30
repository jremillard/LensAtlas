# Zoom projection lens, 13 elements, focal length 1 to 1.32

- lens: US7773309B2/example-2
- source: US7773309B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.32
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 13 elements with spherical surfaces only. The focal length is 1 to 1.32. The last block of
glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d11 | d15 | d22 | d26 |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.54313 | 0.25755 | 0.45058 | 0.00576 | -0.01178752 |
| 2 | 1.2 | 0.34318 | 0.11368 | 0.58967 | 0.21048 | -0.01710729 |
| 3 | 1.32 | 0.25735 | 0.01927 | 0.67514 | 0.30526 | -0.02064139 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3321 | 0.29633 | 1.80642 / 34.7 | element 1 |
| 2 | 5.3184 | 0.01936 | air |  |
| 3 | 2.4473 | 0.08712 | 1.59143 / 60.9 | element 2 |
| 4 | 0.6838 | 0.31997 | air |  |
| 5 | -2.1461 | 0.05421 | 1.59143 / 60.9 | element 3 |
| 6 | 1.3686 | d6 | air |  |
| 7 | -1.6477 | 0.05615 | 1.81264 / 25.2 | element 4 |
| 8 | 0.968 | 0.26608 | 1.72794 / 37.7 | element 5 |
| 9 | -1.3966 | 0.00387 | air |  |
| 10 | 1.2151 | 0.12958 | 1.80642 / 34.7 | element 6 |
| 11 | 8.5668 | d11 | air |  |
| 12 | 2.0171 | 0.08015 | 1.48915 / 70 | element 7 |
| 13 | 6.6734 | 0.14886 | air |  |
| 14 | 5.12 | 0.05212 | 1.59143 / 60.9 | element 8 |
| 15 | -8.4492 | d15 | air |  |
| 16 | 1.252 | 0.05807 | 1.48915 / 70 | element 9 |
| 17 | 0.8063 | 0.15936 | air |  |
| 18 | -0.5114 | 0.04162 | 1.81264 / 25.2 | element 10 |
| 19 | 2.1535 | 0.21358 | 1.48915 / 70 | element 11 |
| 20 | -0.7456 | 0.00386 | air |  |
| 21 | 13.7806 | 0.19441 | 1.71615 / 53.6 | element 12 |
| 22 | -1.0394 | d22 | air |  |
| 23 | 1.9821 | 0.14209 | 1.81264 / 25.2 | element 13 |
| 24 | -7.2359 | 0.34828 | air |  |
| 25 | infinity | 0.91574 | 1.51825 / 63.9 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.0048 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 1.32 | mm | 0.00528 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field are not given in the text.
- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
