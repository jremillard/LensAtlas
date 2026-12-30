# Camera lens, 16 elements, 0.1199 mm, f/1.8

- lens: US4110005A/table-c-with-attachment
- source: US4110005A
- example: Table C, with the wide-angle attachment in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.1199
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Karl Vockenhuber and Raimund Hauser from the patent "Wide-angle attachment for
varifocal objective". It has 16 elements with spherical surfaces only. The focal length is 0.1199 mm
at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.034 behind surface 22, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.64 | 0.1 | 1.805 / 25.4 | element 1 |
| 2 | 1.35 | 0.29 | air |  |
| 3 | 5.64 | 0.1 | 1.805 / 25.4 | element 2 |
| 4 | 1.35 | 0.21 | air |  |
| 5 | 5.279 | 0.084 | 1.805 / 25.4 | element 3 |
| 6 | 1.67 | 0.276 | 1.62 / 60.3 | element 4 |
| 7 | infinity | 0.004 | air |  |
| 8 | 2.339 | 0.1 | 1.658 / 50.9 | element 5 |
| 9 | 4.191 | 0.004 | air |  |
| 10 | 1.583 | 0.221 | 1.658 / 50.9 | element 6 |
| 11 | 7.391 | 0.029 | air |  |
| 12 | 5.201 | 0.038 | 1.691 / 54.7 | element 7 |
| 13 | 0.459 | 0.153 | air |  |
| 14 | -0.877 | 0.038 | 1.669 / 57.4 | element 8 |
| 15 | 0.639 | 0.113 | 1.805 / 25.4 | element 9 |
| 16 | 7.187 | 1.198 | air |  |
| 17 | -0.576 | 0.042 | 1.624 / 47 | element 10 |
| 18 | -1.459 | 0.016 | air |  |
| 19 | 1.055 | 0.102 | 1.689 / 49.5 | element 11 |
| 20 | -1.682 | 0.038 | air |  |
| 21 | infinity | 0.209 | 1.517 / 64.2 | element 12 |
| 22 | infinity | 0.138 | air |  |
| 23 | 1.785 | 0.088 | 1.62 / 60.3 | element 13 |
| 24 | -1.785 | 0.004 | air |  |
| 25 | 0.614 | 0.109 | 1.717 / 48 | element 14 |
| 26 | 15.718 | 0.031 | air |  |
| 27 | -0.826 | 0.251 | 1.785 / 26.1 | element 15 |
| 28 | 0.468 | 0.107 | air |  |
| 29 | 0.967 | 0.163 | 1.72 / 50.4 | element 16 |
| 30 | -0.618 | 0.5850217 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_a | focal length of the attachment | surfaces 1 to 4 | -1.033 | mm | 0.005 | printed | text.md, below the table; the minus sign is ours, the lenses are negative |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints an image angle of about 180 degrees for the close-focus place (focal
  length 0.11).
- Lengths are for a middle focal length of 1.
- Radius r26 is printed without its sign in the text (0.826). Used: -0.826, as in table D and as
  needed for the printed focal lengths.
- The surfaces with the glass 1.517 are the prism to the viewfinder.
- The attachment is made for close focusing: the moving groups go to a place outside the zoom range
  that the patent does not print. This file has them at the short end of the zoom range instead, for
  an object far away. The patent prints the focal length 0.11 for the close-focus place.
- The table was read by an AI from the text of the patent and traced before it was taken.
