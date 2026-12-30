# Zoom lens, 8 elements, 1 to 2.78 mm, f/5.6

- lens: US4249798A/table-iv
- source: US4249798A
- example: Table IV in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.78
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Miniature camera with zoom lens". It has 8
elements with spherical surfaces only. The focal length is 1 to 2.78 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: behind surface 9, at the distance s9 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d4 | d9 | s9 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.87 | 0.15 | 0.11 | 1.25 | 0.9059939 |
| 2 | 1.74 | 2.53 | 0.09 | 0.05 | 2.65 | 0.892886 |
| 3 | 2.78 | 1.48 | 0.17 | 0.13 | 3.62 | 0.8925181 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.01 | 0.12 | 1.785 / 25.7 | element 1 |
| 2 | -3.98 | 0.01 | air |  |
| 3 | -5.4 | 0.09 | 1.654 / 57.5 | element 2 |
| 4 | 1.43 | d4 | air |  |
| 5 | 2.24 | 0.11 | 1.697 / 55.5 | element 3 |
| 6 | -16.57 | 0.01 | air |  |
| 7 | 1.08 | 0.16 | 1.697 / 55.5 | element 4 |
| 8 | -3.67 | 0.05 | 1.785 / 25.7 | element 5 |
| 9 | 3.98 | d9 | air |  |
| 10 | 2.03 | 0.05 | 1.511 / 57.8 | element 6 |
| 11 | 0.67 | d11 | air |  |
| 12 | 3.67 | 0.22 | 1.697 / 55.5 | element 7 |
| 13 | -1.59 | 0.06 | air |  |
| 14 | -1.38 | 0.09 | 1.785 / 25.7 | element 8 |
| 15 | -3.11 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Table IV in text.md |
| f_2 | focal length | position 2 | 1.74 | mm | 0.035 | printed | Table IV in text.md |
| f_3 | focal length | position 3 | 2.78 | mm | 0.111 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent puts it 0.04 in front of surface 10. s9 is calculated from this and d9.
- The patent prints the numbers with two decimals only, for a focal length of 1. The numbers give
  the focal lengths 1.001, 1.741, 2.779 and a back focus of 0.91, 0.89, 0.89; the patent prints 1,
  1.74, 2.78 and 0.91. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
