# Zoom lens, 8 elements, 1 to 2 mm, f/4

- lens: US4249798A/table-ii
- source: US4249798A
- example: Table II in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Miniature camera with zoom lens". It has 8
elements with spherical surfaces only. The focal length is 1 to 2 mm at f/4. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: behind surface 8, at the distance s8 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d4 | d8 | s8 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.12 | 0.19 | 0.17 | 0.91 | 0.6379828 |
| 2 | 1.5 | 1.45 | 0.2 | 0.18 | 1.57 | 0.6205041 |
| 3 | 2 | 0.99 | 0.23 | 0.21 | 2.01 | 0.5951368 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.93 | 0.1 | 1.673 / 32.2 | element 1 |
| 2 | -4.69 | 0.004 | air |  |
| 3 | -7.19 | 0.07 | 1.62 / 60.3 | element 2 |
| 4 | 0.89 | d4 | air |  |
| 5 | 0.92 | 0.16 | 1.639 / 55.5 | element 3 |
| 6 | -19.68 | 0.08 | air |  |
| 7 | 1.22 | 0.13 | 1.63 / 58.3 | element 4 |
| 8 | -19.14 | d8 | air |  |
| 9 | -1.62 | 0.04 | 1.673 / 32.2 | element 5 |
| 10 | 0.39 | 0.01 | air |  |
| 11 | 0.43 | 0.08 | 1.658 / 57.3 | element 6 |
| 12 | 1.18 | d12 | air |  |
| 13 | 23.63 | 0.04 | 1.689 / 31.2 | element 7 |
| 14 | -6.81 | 0.004 | air |  |
| 15 | 0.92 | 0.09 | 1.713 / 53.9 | element 8 |
| 16 | 3.03 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Table II in text.md |
| f_2 | focal length | position 2 | 1.5 | mm | 0.03 | printed | Table II in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.04 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent puts it 0.02 in front of surface 9. s8 is calculated from this and d8.
- The patent prints the numbers with two decimals only, for a focal length of 1. The numbers give
  the focal lengths 1.004, 1.505, 2.024 and a back focus of 0.64, 0.62, 0.60; the patent prints 1,
  1.5, 2 and 0.61. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
