# Zoom lens, 13 elements, 0.43 to 2.03 mm, f/1.9

- lens: US4110005A/table-b-objective
- source: US4110005A
- example: Table B, objective without attachment in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.43 to 2.03
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Wide-angle attachment for
varifocal objective". It has 13 elements with spherical surfaces only. The focal length is 0.43 to
2.03 mm at f/1.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.23 behind surface 17, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d13 | d15 | d25 |
|---|---|---|---|---|---|
| 1 | 0.43 | 0.04 | 1.09 | 0.1 | 0.7434152 |
| 2 | 1 | 0.69 | 0.32 | 0.22 | 0.7453604 |
| 3 | 2.03 | 1.03 | 0.14 | 0.06 | 0.7417328 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.308 | 0.07 | 1.805 / 25.4 | element 1 |
| 2 | 1.976 | 0.06 | air |  |
| 3 | 2.082 | 0.26 | 1.62 / 60.3 | element 2 |
| 4 | infinity | 0.01 | air |  |
| 5 | 2.341 | 0.15 | 1.623 / 58.1 | element 3 |
| 6 | 4.961 | 0.01 | air |  |
| 7 | 1.805 | 0.22 | 1.623 / 58.1 | element 4 |
| 8 | 12.664 | d8 | air |  |
| 9 | 5.981 | 0.05 | 1.658 / 50.9 | element 5 |
| 10 | 0.567 | 0.16 | air |  |
| 11 | -1.086 | 0.05 | 1.669 / 57.4 | element 6 |
| 12 | 0.652 | 0.15 | 1.805 / 25.4 | element 7 |
| 13 | 7.039 | d13 | air |  |
| 14 | -0.639 | 0.05 | 1.624 / 47 | element 8 |
| 15 | -1.288 | d15 | air |  |
| 16 | 1.097 | 0.1 | 1.691 / 54.7 | element 9 |
| 17 | -3.661 | 0.46 | air |  |
| 18 | 2.052 | 0.1 | 1.62 / 60.3 | element 10 |
| 19 | -2.052 | 0.01 | air |  |
| 20 | 0.686 | 0.13 | 1.717 / 48 | element 11 |
| 21 | 26.527 | 0.04 | air |  |
| 22 | -0.848 | 0.16 | 1.785 / 26.1 | element 12 |
| 23 | 0.535 | 0.18 | air |  |
| 24 | 1.614 | 0.19 | 1.72 / 50.4 | element 13 |
| 25 | -0.639 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.43 | mm | 0.00172 | printed | Table B, objective without attachment in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table B, objective without attachment in text.md |
| f_3 | focal length | position 3 | 2.03 | mm | 0.00812 | printed | Table B, objective without attachment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a middle focal length of 1.
- The diaphragm stands between the zoom part and the fixed rear group; its exact place is not
  printed.
- The lengths of the zoom spaces are printed with two decimals only; the calculated long focal
  length is 2.008 (printed 2.03).
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful values** `f_2`, `f_3` (calculated 1.00627 and 2.00806): the reason is given in the
  notes above.
