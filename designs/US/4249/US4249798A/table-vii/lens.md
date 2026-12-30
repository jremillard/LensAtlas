# Zoom lens, 6 elements, 1 to 3 mm, f/4

- lens: US4249798A/table-vii
- source: US4249798A
- example: Table VII in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Miniature camera with zoom lens". It has 6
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

| position | focal length | d4 | d8 | s8 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.3 | 0.13 | 0.08 | 1 | 0.6531046 |
| 2 | 1.82 | 2.2 | 0.12 | 0.07 | 2.11 | 0.6535477 |
| 3 | 3 | 1.25 | 0.14 | 0.09 | 3.04 | 0.7808875 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.53 | 0.13 | 1.806 / 39.1 | element 1 |
| 2 | -4.26 | 0.005 | air |  |
| 3 | -4.57 | 0.09 | 1.697 / 55.5 | element 2 |
| 4 | 1.22 | d4 | air |  |
| 5 | 1.26 | 0.24 | 1.71 / 52.9 | element 3 |
| 6 | -4.37 | 0.005 | air |  |
| 7 | 0.74 | 0.2 | 1.708 / 53.2 | element 4 |
| 8 | 2.28 | d8 | air |  |
| 9 | -68.34 | 0.05 | 1.805 / 26.5 | element 5 |
| 10 | 0.51 | d10 | air |  |
| 11 | 1.49 | 0.16 | 1.603 / 60.7 | element 6 |
| 12 | -8.3 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Table VII in text.md |
| f_2 | focal length | position 2 | 1.82 | mm | 0.036 | printed | Table VII in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.12 | printed | Table VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent puts it 0.05 in front of surface 9. s8 is calculated from this and d8.
- The patent prints the numbers with two decimals only, for a focal length of 1. The numbers give
  the focal lengths 1.012, 1.817, 2.890 and a back focus of 0.65, 0.65, 0.78; the patent prints 1,
  1.82, 3 and 0.59. The tolerance is wide for this reason.
- The patent prints the focal length -0.76 for the third group; the numbers of the table give -0.63,
  as in tables VIII and IX. With -0.76 the printed focal lengths would not follow, so that value is
  taken for a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
