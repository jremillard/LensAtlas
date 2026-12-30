# Zoom lens, 7 elements, 1 to 3 mm, f/4

- lens: US4249798A/table-ix
- source: US4249798A
- example: Table IX in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Miniature camera with zoom lens". It has 7
elements with spherical surfaces only. The focal length is 1 to 3 mm at f/4. The table gives 3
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

| position | focal length | d4 | d8 | s8 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.24 | 0.12 | 0.07 | 0.85 | 0.6784832 |
| 2 | 1.82 | 2.1 | 0.12 | 0.07 | 1.99 | 0.6334338 |
| 3 | 3 | 1.14 | 0.15 | 0.1 | 2.92 | 0.7102466 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.17 | 0.13 | 1.805 / 31.6 | element 1 |
| 2 | -5.77 | 0.005 | air |  |
| 3 | -26.81 | 0.09 | 1.656 / 57.4 | element 2 |
| 4 | 1.19 | d4 | air |  |
| 5 | 1.35 | 0.22 | 1.713 / 52.2 | element 3 |
| 6 | -4.17 | 0.005 | air |  |
| 7 | 0.77 | 0.19 | 1.697 / 55.5 | element 4 |
| 8 | 2.36 | d8 | air |  |
| 9 | 46.38 | 0.16 | 1.805 / 26.5 | element 5 |
| 10 | 0.5 | d10 | air |  |
| 11 | 1.05 | 0.05 | 1.806 / 40.7 | element 6 |
| 12 | 0.87 | 0.005 | air |  |
| 13 | 0.88 | 0.17 | 1.493 / 66.2 | element 7 |
| 14 | -5.02 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Table IX in text.md |
| f_2 | focal length | position 2 | 1.82 | mm | 0.036 | printed | Table IX in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.12 | printed | Table IX in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent puts it 0.05 in front of surface 9. s8 is calculated from this and d8.
- The patent prints the numbers with two decimals only, for a focal length of 1. The numbers give
  the focal lengths 1.011, 1.853, 3.019 and a back focus of 0.68, 0.63, 0.71; the patent prints 1,
  1.82, 3 and 0.68. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
