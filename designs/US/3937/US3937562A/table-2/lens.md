# Zoom lens, 12 elements, 0.594 to 1.683 mm, f/1.2

- lens: US3937562A/table-2
- source: US3937562A
- example: Tables 1 and 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.594 to 1.683
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Three-component varifocal
objective". It has 12 elements with spherical surfaces only. The focal length is 0.594 to 1.683 mm
at f/1.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.27.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d11 | d22 |
|---|---|---|---|---|
| 1 | 0.594 | 0.05 | 2.06 | 0.7345165 |
| 2 | 1 | 0.78 | 1.63 | 0.7344039 |
| 3 | 1.683 | 1.21 | 0.9 | 0.7355557 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.706 | 0.15 | 1.805 / 25.4 | element 1 |
| 2 | 2.628 | 0.21 | air |  |
| 3 | 3.408 | 0.43 | 1.603 / 60.6 | element 2 |
| 4 | -18.304 | 0.01 | air |  |
| 5 | 2.278 | 0.52 | 1.658 / 50.9 | element 3 |
| 6 | -130.31 | d6 | air |  |
| 7 | 40.501 | 0.08 | 1.713 / 53.8 | element 4 |
| 8 | 0.999 | 0.24 | air |  |
| 9 | -3.78 | 0.08 | 1.641 / 60.1 | element 5 |
| 10 | 1.17 | 0.21 | 1.847 / 23.8 | element 6 |
| 11 | 4.173 | d11 | air |  |
| 12 | 2.794 | 0.21 | 1.717 / 48 | element 7 |
| 13 | -3.655 | 0.01 | air |  |
| 14 | 0.955 | 0.42 | 1.657 / 36.7 | element 8 |
| 15 | -1.513 | 0.04 | 1.805 / 25.4 | element 9 |
| 16 | 3.8 | 0.08 | air |  |
| 17 | -2.166 | 0.19 | 1.847 / 23.8 | element 10 |
| 18 | 1.03 | 0.15 | air |  |
| 19 | 5.136 | 0.23 | 1.713 / 53.8 | element 11 |
| 20 | -1.036 | 0.01 | air |  |
| 21 | 1.153 | 0.23 | 1.641 / 60.1 | element 12 |
| 22 | 42.916 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.594 | mm | 0.00238 | printed | Tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Tables 1 and 2 in text.md |
| f_3 | focal length | position 3 | 1.683 | mm | 0.00673 | printed | Tables 1 and 2 in text.md |
| f_a | focal length of the first component | surfaces 1 to 6 | 3.2 | mm | 0.01 | printed | text.md, below Table 1 |
| f_b | focal length of the second component | surfaces 7 to 11 | -1.06 | mm | 0.005 | printed | text.md, below Table 1 |
| f_c | focal length of the fixed rear component | surfaces 12 to 22 | 1.17 | mm | 0.005 | printed | text.md, above Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the second and the third component (space d11), in front of the
  fixed rear component. Its distance from it is not printed, only that it has room at the longest
  focal length, where d11 is 0.9.
- Table 2 gives only the fixed rear component; the front part (surfaces 1 to 11) is that of Table 1.
- Lengths are for a middle focal length of 1 and have two or three decimals. The printed image
  diagonal is 0.54.
- The lens of Table 1 is not filed here because US3989349A table 1 has the same numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
