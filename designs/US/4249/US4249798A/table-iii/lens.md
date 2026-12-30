# Zoom lens, 8 elements, 1 to 2.78 mm, f/5.6

- lens: US4249798A/table-iii
- source: US4249798A
- example: Table III in text.md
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
| 1 | 1 | 4.02 | 0.19 | 0.16 | 1.25 | 0.9064893 |
| 2 | 1.74 | 2.63 | 0.09 | 0.06 | 2.74 | 0.8757929 |
| 3 | 2.78 | 1.54 | 0.19 | 0.16 | 3.72 | 0.8783406 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.54 | 0.12 | 1.785 / 25.7 | element 1 |
| 2 | -4.15 | 0.01 | air |  |
| 3 | -5.79 | 0.09 | 1.658 / 57.3 | element 2 |
| 4 | 1.48 | d4 | air |  |
| 5 | 2.12 | 0.11 | 1.697 / 55.5 | element 3 |
| 6 | -146.9 | 0.01 | air |  |
| 7 | 1.24 | 0.16 | 1.697 / 55.5 | element 4 |
| 8 | -4 | 0.05 | 1.785 / 25.7 | element 5 |
| 9 | 4.2 | d9 | air |  |
| 10 | 1.59 | 0.05 | 1.518 / 59 | element 6 |
| 11 | 0.72 | d11 | air |  |
| 12 | 3.44 | 0.22 | 1.697 / 55.5 | element 7 |
| 13 | -1.62 | 0.06 | air |  |
| 14 | -1.4 | 0.09 | 1.785 / 25.7 | element 8 |
| 15 | -3.45 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Table III in text.md |
| f_2 | focal length | position 2 | 1.74 | mm | 0.035 | printed | Table III in text.md |
| f_3 | focal length | position 3 | 2.78 | mm | 0.111 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent puts it 0.03 in front of surface 10. s9 is calculated from this and d9.
- The patent prints the numbers with two decimals only, for a focal length of 1. The numbers give
  the focal lengths 0.999, 1.741, 2.788 and a back focus of 0.91, 0.88, 0.88; the patent prints 1,
  1.74, 2.78 and 0.91. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
