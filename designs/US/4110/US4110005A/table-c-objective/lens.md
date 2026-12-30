# Zoom lens, 14 elements, 0.299 to 2.219 mm, f/1.8

- lens: US4110005A/table-c-objective
- source: US4110005A
- example: Table C, objective without attachment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.299 to 2.219
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Wide-angle attachment for
varifocal objective". It has 14 elements with spherical surfaces only. The focal length is 0.299 to
2.219 mm at f/1.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.034 behind surface 18, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d7 | d12 | d14 | d26 |
|---|---|---|---|---|---|
| 1 | 0.299 | 0.029 | 1.198 | 0.016 | 0.550351 |
| 2 | 1 | 0.821 | 0.249 | 0.172 | 0.5505156 |
| 3 | 2.219 | 1.112 | 0.114 | 0.016 | 0.5523784 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.279 | 0.084 | 1.805 / 25.4 | element 1 |
| 2 | 1.67 | 0.276 | 1.62 / 60.3 | element 2 |
| 3 | infinity | 0.004 | air |  |
| 4 | 2.339 | 0.1 | 1.658 / 50.9 | element 3 |
| 5 | 4.191 | 0.004 | air |  |
| 6 | 1.583 | 0.221 | 1.658 / 50.9 | element 4 |
| 7 | 7.391 | d7 | air |  |
| 8 | 5.201 | 0.038 | 1.691 / 54.7 | element 5 |
| 9 | 0.459 | 0.153 | air |  |
| 10 | -0.877 | 0.038 | 1.669 / 57.4 | element 6 |
| 11 | 0.639 | 0.113 | 1.805 / 25.4 | element 7 |
| 12 | 7.187 | d12 | air |  |
| 13 | -0.576 | 0.042 | 1.624 / 47 | element 8 |
| 14 | -1.459 | d14 | air |  |
| 15 | 1.055 | 0.102 | 1.689 / 49.5 | element 9 |
| 16 | -1.682 | 0.038 | air |  |
| 17 | infinity | 0.209 | 1.517 / 64.2 | element 10 |
| 18 | infinity | 0.138 | air |  |
| 19 | 1.785 | 0.088 | 1.62 / 60.3 | element 11 |
| 20 | -1.785 | 0.004 | air |  |
| 21 | 0.614 | 0.109 | 1.717 / 48 | element 12 |
| 22 | 15.718 | 0.031 | air |  |
| 23 | -0.826 | 0.251 | 1.785 / 26.1 | element 13 |
| 24 | 0.468 | 0.107 | air |  |
| 25 | 0.967 | 0.163 | 1.72 / 50.4 | element 14 |
| 26 | -0.618 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.299 | mm | 0.0012 | printed | Table C, objective without attachment in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table C, objective without attachment in text.md |
| f_3 | focal length | position 3 | 2.219 | mm | 0.00888 | printed | Table C, objective without attachment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a middle focal length of 1.
- Radius r26 is printed without its sign in the text (0.826). Used: -0.826, as in table D and as
  needed for the printed focal lengths.
- The surfaces with the glass 1.517 are the prism to the viewfinder.
- The table was read by an AI from the text of the patent and traced before it was taken.
