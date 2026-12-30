# Zoom lens, 14 elements, 0.359 to 2.666 mm, f/1.8

- lens: US4066340A/table-c
- source: US4066340A
- example: Table C in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.359 to 2.666
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Basic lens assembly for series
of zoom objectives of different varifocal ratios". It has 14 elements with spherical surfaces only.
The focal length is 0.359 to 2.666 mm at f/1.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.045 behind surface 18, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.177.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d7 | d12 | d14 | d26 |
|---|---|---|---|---|---|
| 1 | 0.359 | 0.04 | 1.399 | 0.023 | 0.6498443 |
| 2 | 1 | 0.88 | 0.38 | 0.202 | 0.6502554 |
| 3 | 2.666 | 1.332 | 0.106 | 0.024 | 0.652686 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.299 | 0.1 | 1.805 / 25.4 | element 1 |
| 2 | 1.992 | 0.384 | 1.62 / 60.3 | element 2 |
| 3 | infinity | 0.005 | air |  |
| 4 | 2.79 | 0.13 | 1.658 / 50.9 | element 3 |
| 5 | 5.12 | 0.005 | air |  |
| 6 | 1.906 | 0.254 | 1.658 / 50.9 | element 4 |
| 7 | 8.868 | d7 | air |  |
| 8 | 6.205 | 0.045 | 1.691 / 54.7 | element 5 |
| 9 | 0.524 | 0.204 | air |  |
| 10 | -0.894 | 0.045 | 1.62 / 60.3 | element 6 |
| 11 | 0.761 | 0.135 | 1.805 / 25.4 | element 7 |
| 12 | 15.587 | d12 | air |  |
| 13 | -0.867 | 0.05 | 1.784 / 43.9 | element 8 |
| 14 | -2.201 | d14 | air |  |
| 15 | 1.399 | 0.12 | 1.691 / 54.7 | element 9 |
| 16 | -1.745 | 0.045 | air |  |
| 17 | infinity | 0.249 | 1.517 / 64.2 | element 10 |
| 18 | infinity | 0.09 | air |  |
| 19 | 2.187 | 0.105 | 1.744 / 44.8 | element 11 |
| 20 | -3.174 | 0.025 | air |  |
| 21 | 0.74 | 0.12 | 1.744 / 44.8 | element 12 |
| 22 | infinity | 0.037 | air |  |
| 23 | -0.986 | 0.349 | 1.847 / 23.8 | element 13 |
| 24 | 0.574 | 0.06 | air |  |
| 25 | 1.692 | 0.234 | 1.735 / 41.4 | element 14 |
| 26 | -0.593 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.359 | mm | 0.00144 | printed | Table C in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table C in text.md |
| f_3 | focal length | position 3 | 2.666 | mm | 0.0107 | printed | Table C in text.md |
| f_a | focal length of the first group | surfaces 1 to 7 | 2.435 | mm | 0.009 | printed | text.md, table of table C |
| f_b | focal length of the second group | surfaces 8 to 12 | -0.548 | mm | 0.003 | printed | text.md, table of table C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the zoom part (table C) and the rear lens (table O) separately; here they are
  joined. The space between them (s6) follows from the printed sum s3 + s5 + s6 = 1.462.
- Lengths are for a middle focal length of 1 and have three decimals.
- The text prints the space s8" in the rear lens as 0.90, the claim as 0.09. Used: 0.09, with which
  the light is better focused. A diaphragm stands in this space.
- The patent prints the image diagonal 0.354. The diaphragm stands in the space behind the prism;
  its exact place is not printed, so the middle of the space is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful value** `f_3` (calculated 2.65355): the reason is given in the notes above.
