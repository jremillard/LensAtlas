# Zoom projection lens, 15 elements, focal length 1 to 1.4, f/2.8

- lens: US7672062B2/example-1
- source: US7672062B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.4
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 15 elements with spherical surfaces only. The focal length is 1 to 1.4 at f/2.8. The last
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
| 1 | 1 | 2.8 | 0.051 | 0.7576 | 0.4022 | 0.3084 | -2.09675e-05 |
| 2 | 1.183 | 2.8 | 0.3795 | 0.4941 | 0.4004 | 0.2453 | -1.06662e-05 |
| 3 | 1.4 | 2.8 | 0.6824 | 0.2415 | 0.3861 | 0.2092 | 4.2635e-06 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.0889 | 0.0875 | 1.80518 / 25.4 | element 1 |
| 2 | 2.4438 | 0.1197 | air |  |
| 3 | 2.5985 | 0.3392 | 1.7859 / 44.2 | element 2 |
| 4 | 22.1825 | 0.0068 | air |  |
| 5 | 3.4228 | 0.2623 | 1.7859 / 44.2 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | 3.1024 | 0.0602 | 1.497 / 81.6 | element 4 |
| 8 | 1.0215 | 0.3665 | air |  |
| 9 | -3.9881 | 0.0545 | 1.497 / 81.6 | element 5 |
| 10 | 0.9041 | 0.0618 | air |  |
| 11 | 0.9505 | 0.182 | 1.72916 / 54.7 | element 6 |
| 12 | 2.3695 | d12 | air |  |
| 13 | -2.932 | 0.0391 | 1.62041 / 60.3 | element 7 |
| 14 | 1.1885 | 0.2185 | air |  |
| 15 | 2.819 | 0.0619 | 1.713 / 53.9 | element 8 |
| 16 | infinity | d16 | air |  |
| 17 | 3.5909 | 0.0994 | 1.80518 / 25.4 | element 9 |
| 18 | -6.8763 | d18 | air |  |
| 19 | infinity | 1.1609 | air | stop |
| 20 | -17.7257 | 0.0759 | 1.804 / 46.6 | element 10 |
| 21 | 3.1158 | 0.0344 | air |  |
| 22 | 3.2657 | 0.1734 | 1.497 / 81.6 | element 11 |
| 23 | -2.3866 | 0.0071 | air |  |
| 24 | 7.3812 | 0.2529 | 1.497 / 81.6 | element 12 |
| 25 | -1.4253 | 0.0579 | air |  |
| 26 | -1.3622 | 0.0536 | 1.80518 / 25.4 | element 13 |
| 27 | -2.8456 | 0.0068 | air |  |
| 28 | 6.8156 | 0.1416 | 1.497 / 81.6 | element 14 |
| 29 | -3.2576 | 0.2799 | air |  |
| 30 | 3.8328 | 0.1148 | 1.51633 / 64.1 | element 15 |
| 31 | -37.8948 | 0.4763 | air |  |
| 32 | infinity | 2.3 | 1.68893 / 31.1 | glass block or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 1.183 | mm | 0.00473 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 1.4 | mm | 0.0056 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-number: it stays the same over the whole zoom range. The field is not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
