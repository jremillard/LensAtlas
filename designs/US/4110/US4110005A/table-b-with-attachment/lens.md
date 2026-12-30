# Camera lens, 15 elements, 0.27154 mm, f/1.9

- lens: US4110005A/table-b-with-attachment
- source: US4110005A
- example: Table B, with the wide-angle attachment in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.27154
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Karl Vockenhuber and Raimund Hauser from the patent "Wide-angle attachment for
varifocal objective". It has 15 elements with spherical surfaces only. The focal length is 0.27154
mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.23 behind surface 21, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.14 | 0.13 | 1.805 / 25.4 | element 1 |
| 2 | 1.47 | 0.26 | air |  |
| 3 | 2.14 | 0.13 | 1.805 / 25.4 | element 2 |
| 4 | 1.47 | 0.36 | air |  |
| 5 | 6.308 | 0.07 | 1.805 / 25.4 | element 3 |
| 6 | 1.976 | 0.06 | air |  |
| 7 | 2.082 | 0.26 | 1.62 / 60.3 | element 4 |
| 8 | infinity | 0.01 | air |  |
| 9 | 2.341 | 0.15 | 1.623 / 58.1 | element 5 |
| 10 | 4.961 | 0.01 | air |  |
| 11 | 1.805 | 0.22 | 1.623 / 58.1 | element 6 |
| 12 | 12.664 | 0.04 | air |  |
| 13 | 5.981 | 0.05 | 1.658 / 50.9 | element 7 |
| 14 | 0.567 | 0.16 | air |  |
| 15 | -1.086 | 0.05 | 1.669 / 57.4 | element 8 |
| 16 | 0.652 | 0.15 | 1.805 / 25.4 | element 9 |
| 17 | 7.039 | 1.09 | air |  |
| 18 | -0.639 | 0.05 | 1.624 / 47 | element 10 |
| 19 | -1.288 | 0.1 | air |  |
| 20 | 1.097 | 0.1 | 1.691 / 54.7 | element 11 |
| 21 | -3.661 | 0.46 | air |  |
| 22 | 2.052 | 0.1 | 1.62 / 60.3 | element 12 |
| 23 | -2.052 | 0.01 | air |  |
| 24 | 0.686 | 0.13 | 1.717 / 48 | element 13 |
| 25 | 26.527 | 0.04 | air |  |
| 26 | -0.848 | 0.16 | 1.785 / 26.1 | element 14 |
| 27 | 0.535 | 0.18 | air |  |
| 28 | 1.614 | 0.19 | 1.72 / 50.4 | element 15 |
| 29 | -0.639 | 0.7808202 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_a | focal length of the attachment | surfaces 1 to 4 | -3.11 | mm | 0.005 | printed | text.md, below the table; the minus sign is ours, the lenses are negative |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints an image angle of 90 degrees for the close-focus place (focal length
  0.22).
- Lengths are for a middle focal length of 1.
- The diaphragm stands between the zoom part and the fixed rear group; its exact place is not
  printed.
- The lengths of the zoom spaces are printed with two decimals only; the calculated long focal
  length is 2.008 (printed 2.03).
- The attachment is made for close focusing: the moving groups go to a place outside the zoom range
  that the patent does not print. This file has them at the short end of the zoom range instead, for
  an object far away. The patent prints the focal length 0.22 for the close-focus place.
- The table was read by an AI from the text of the patent and traced before it was taken.
