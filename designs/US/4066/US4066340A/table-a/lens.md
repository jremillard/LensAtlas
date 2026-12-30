# Zoom lens, 13 elements, 0.449 to 1.798 mm, f/1.8

- lens: US4066340A/table-a
- source: US4066340A
- example: Table A in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.449 to 1.798
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Basic lens assembly for series
of zoom objectives of different varifocal ratios". It has 13 elements with spherical surfaces only.
The focal length is 0.449 to 1.798 mm at f/1.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.045 behind surface 17, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.177.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d11 | d13 | d25 |
|---|---|---|---|---|---|
| 1 | 0.449 | 0.03 | 1.009 | 0.07 | 0.6502433 |
| 2 | 1 | 0.641 | 0.3 | 0.168 | 0.649232 |
| 3 | 1.798 | 0.947 | 0.091 | 0.071 | 0.6489245 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.102 | 0.075 | 1.805 / 25.4 | element 1 |
| 2 | 1.499 | 0.075 | air |  |
| 3 | 1.62 | 0.252 | 1.603 / 60.6 | element 2 |
| 4 | infinity | 0.005 | air |  |
| 5 | 1.62 | 0.252 | 1.603 / 60 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | 3.764 | 0.05 | 1.713 / 53.8 | element 4 |
| 8 | 0.571 | 0.167 | air |  |
| 9 | -0.722 | 0.05 | 1.622 / 53.2 | element 5 |
| 10 | 0.876 | 0.132 | 1.805 / 25.4 | element 6 |
| 11 | -6.448 | d11 | air |  |
| 12 | -0.867 | 0.05 | 1.784 / 43.9 | element 7 |
| 13 | -2.201 | d13 | air |  |
| 14 | 1.399 | 0.12 | 1.691 / 54.7 | element 8 |
| 15 | -1.745 | 0.045 | air |  |
| 16 | infinity | 0.249 | 1.517 / 64.2 | element 9 |
| 17 | infinity | 0.09 | air |  |
| 18 | 2.187 | 0.105 | 1.744 / 44.8 | element 10 |
| 19 | -3.174 | 0.025 | air |  |
| 20 | 0.74 | 0.12 | 1.744 / 44.8 | element 11 |
| 21 | infinity | 0.037 | air |  |
| 22 | -0.986 | 0.349 | 1.847 / 23.8 | element 12 |
| 23 | 0.574 | 0.06 | air |  |
| 24 | 1.692 | 0.234 | 1.735 / 41.4 | element 13 |
| 25 | -0.593 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.449 | mm | 0.0018 | printed | Table A in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table A in text.md |
| f_3 | focal length | position 3 | 1.798 | mm | 0.00719 | printed | Table A in text.md |
| f_a | focal length of the first group | surfaces 1 to 6 | 2.111 | mm | 0.009 | printed | text.md, table of table A |
| f_b | focal length of the second group | surfaces 7 to 11 | -0.612 | mm | 0.003 | printed | text.md, table of table A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the zoom part (table A) and the rear lens (table O) separately; here they are
  joined. The space between them (s6) follows from the printed sum s3 + s5 + s6 = 1.109.
- Lengths are for a middle focal length of 1 and have three decimals.
- The text prints the space s8" in the rear lens as 0.90, the claim as 0.09. Used: 0.09, with which
  the light is better focused. A diaphragm stands in this space.
- Radius r5 of the cemented lens is printed as +0.376. Used: +0.876. Only then the second group has
  the printed focal length -0.612 (as printed -0.774), and the three focal lengths of the lens are
  0.450, 1.000 and 1.797 (printed 0.449, 1 and 1.798).
- The patent prints the image diagonal 0.354. The diaphragm stands in the space behind the prism;
  its exact place is not printed, so the middle of the space is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
