# Zoom projection lens, 15 elements, focal length 1 to 1.64, f/2.5

- lens: US7672062B2/example-4
- source: US7672062B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.64
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 15 elements with spherical surfaces only. The focal length is 1 to 1.64 at f/2.5. The last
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
| 1 | 1 | 2.5 | 0.0827 | 1.0584 | 0.1553 | 0.27 | -0.0001331864 |
| 2 | 1.368 | 2.5 | 0.7824 | 0.4731 | 0.1131 | 0.1979 | -0.0001441878 |
| 3 | 1.64 | 2.5 | 1.1361 | 0.1961 | 0.0241 | 0.2102 | -0.000153582 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4977 | 0.1057 | 1.80518 / 25.4 | element 1 |
| 2 | 2.8426 | 0.2863 | air |  |
| 3 | 8.4296 | 0.1783 | 1.5168 / 64.2 | element 2 |
| 4 | infinity | 0.0071 | air |  |
| 5 | 2.5961 | 0.4015 | 1.72916 / 54.7 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | 2.3221 | 0.067 | 1.497 / 81.5 | element 4 |
| 8 | 1.068 | 0.3384 | air |  |
| 9 | -11.3254 | 0.0599 | 1.497 / 81.5 | element 5 |
| 10 | 0.9685 | 0.0924 | air |  |
| 11 | 1.0176 | 0.1983 | 1.72916 / 54.7 | element 6 |
| 12 | 1.9295 | d12 | air |  |
| 13 | -1.8102 | 0.0399 | 1.58144 / 40.7 | element 7 |
| 14 | 1.4949 | 0.4939 | air |  |
| 15 | 3.9943 | 0.1811 | 1.80518 / 25.4 | element 8 |
| 16 | -5.1325 | d16 | air |  |
| 17 | 4.0411 | 0.1715 | 1.713 / 53.9 | element 9 |
| 18 | -12.5857 | d18 | air |  |
| 19 | infinity | 1.2143 | air | stop |
| 20 | -3.8982 | 0.0681 | 1.834 / 37.2 | element 10 |
| 21 | 2.685 | 0.0503 | air |  |
| 22 | 3.1841 | 0.195 | 1.497 / 81.5 | element 11 |
| 23 | -1.9886 | 0.0071 | air |  |
| 24 | 2.6932 | 0.3462 | 1.497 / 81.5 | element 12 |
| 25 | -1.3351 | 0.0722 | air |  |
| 26 | -1.2841 | 0.0564 | 1.64769 / 33.8 | element 13 |
| 27 | -4.1987 | 0.0047 | air |  |
| 28 | 5.35 | 0.1515 | 1.48749 / 70.2 | element 14 |
| 29 | -5.35 | 0.0047 | air |  |
| 30 | 2.7493 | 0.1477 | 1.48749 / 70.2 | element 15 |
| 31 | infinity | 0.4907 | air |  |
| 32 | infinity | 2.11 | 1.51633 / 64.1 | glass block or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 1.368 | mm | 0.00547 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 1.64 | mm | 0.00656 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-number: it stays the same over the whole zoom range. The field is not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
