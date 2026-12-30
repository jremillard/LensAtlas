# Zoom projection lens, 15 elements, focal length 1 to 1.64, f/2.8

- lens: US7672062B2/example-2
- source: US7672062B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.64
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 15 elements with spherical surfaces only. The focal length is 1 to 1.64 at f/2.8. The last
block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d16 | d18 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | 0.0828 | 0.984 | 0.1774 | 0.1958 | -5.50382e-05 |
| 2 | 1.273 | 2.8 | 0.5495 | 0.5966 | 0.1706 | 0.1234 | -5.39884e-05 |
| 3 | 1.64 | 2.8 | 0.9772 | 0.2493 | 0.1065 | 0.107 | -5.41321e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.0236 | 0.0846 | 1.80518 / 25.4 | element 1 |
| 2 | 2.4021 | 0.1098 | air |  |
| 3 | 2.5188 | 0.3442 | 1.48749 / 70.2 | element 2 |
| 4 | 27.5114 | 0.0065 | air |  |
| 5 | 3.0105 | 0.3037 | 1.8061 / 40.9 | element 3 |
| 6 | -54.5766 | d6 | air |  |
| 7 | 5.7105 | 0.0578 | 1.497 / 81.5 | element 4 |
| 8 | 1.1335 | 0.298 | air |  |
| 9 | -5.8525 | 0.0535 | 1.497 / 81.5 | element 5 |
| 10 | 0.9863 | 0.0846 | air |  |
| 11 | 1.0456 | 0.1485 | 1.7725 / 49.6 | element 6 |
| 12 | 2.1641 | d12 | air |  |
| 13 | -1.912 | 0.0369 | 1.5168 / 64.2 | element 7 |
| 14 | 1.2238 | 0.42 | air |  |
| 15 | 3.2026 | 0.0616 | 1.834 / 37.2 | element 8 |
| 16 | -13.2687 | d16 | air |  |
| 17 | 3.9876 | 0.0963 | 1.64769 / 33.8 | element 9 |
| 18 | -5.6819 | d18 | air |  |
| 19 | infinity | 1.1919 | air | stop |
| 20 | -12.0023 | 0.063 | 1.804 / 46.6 | element 10 |
| 21 | 2.4821 | 0.0341 | air |  |
| 22 | 2.6795 | 0.167 | 1.497 / 81.5 | element 11 |
| 23 | -2.6795 | 0.0065 | air |  |
| 24 | 4.6806 | 0.2531 | 1.497 / 81.5 | element 12 |
| 25 | -1.3691 | 0.055 | air |  |
| 26 | -1.2992 | 0.0518 | 1.80518 / 25.4 | element 13 |
| 27 | -2.563 | 0.0065 | air |  |
| 28 | 8.4831 | 0.1586 | 1.497 / 81.5 | element 14 |
| 29 | -3.2931 | 0.3159 | air |  |
| 30 | 3.7703 | 0.1177 | 1.48749 / 70.2 | element 15 |
| 31 | -22.0184 | 0.4553 | air |  |
| 32 | infinity | 2.18 | 1.68893 / 31.1 | glass block or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 1.273 | mm | 0.00509 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 1.64 | mm | 0.00656 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-number: it stays the same over the whole zoom range. The field is not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
