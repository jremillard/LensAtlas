# Zoom lens, 11 elements, 79.816 to 199.513 mm, f/4.5

- lens: US4394072A/table-vii
- source: US4394072A
- example: TABLE VIIA and TABLE VIIB in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 79.816 to 199.513
- f_number: 4.5
- half_field_deg: 14 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film with four groups: a positive front group for focusing,
two negative groups that move for zooming and a positive rear group. The focal length is 79.82 to
199.5 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: between surfaces 15 and 16, in the middle of the space. The text puts the iris between these
  two lenses.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d7 | d10 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 79.816 | 4.5 | 14 | 1.404 | 18.355 | 30.487 | 65.19 |
| 2 | 134.665 | 4.5 | not given | 26.881 | 5.531 | 17.836 | 65.19 |
| 3 | 199.513 | 4.5 | 5.7 | 40.315 | 8.931 | 1 | 65.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.528 | 3.5 | 1.785 / 25.7 | element 1 |
| 2 | 50.985 | 11.6 | 1.517 / 64.2 | element 2 |
| 3 | -271.843 | 0.35 | air |  |
| 4 | 80.093 | 4 | 1.51 / 63.4 | element 3 |
| 5 | 106.058 | d5 | air |  |
| 6 | -125.522 | 1.5 | 1.517 / 64.2 | element 4 |
| 7 | 54.778 | d7 | air |  |
| 8 | -84.673 | 1.5 | 1.589 / 61.3 | element 5 |
| 9 | 30.794 | 3 | 1.785 / 25.7 | element 6 |
| 10 | 72.23 | d10 | air |  |
| 11 | 121.524 | 4 | 1.517 / 64.2 | element 7 |
| 12 | -128.412 | 0.2 | air |  |
| 13 | 38.478 | 6.2 | 1.517 / 64.2 | element 8 |
| 14 | -43.29 | 1.5 | 1.785 / 25.7 | element 9 |
| 15 | -608.956 | 20.194 | air |  |
| 16 | -559.111 | 6 | 1.785 / 25.7 | element 10 |
| 17 | -56.639 | 14.265 | air |  |
| 18 | -26.39 | 1.5 | 1.785 / 25.7 | element 11 |
| 19 | -50.872 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 79.816 | mm | 0.319 | printed | TABLE VIIA and TABLE VIIB in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 65.19 | mm | 1 | printed | TABLE VIIA and TABLE VIIB in text.md |
| f_2 | focal length | position 2 | 134.665 | mm | 0.539 | printed | TABLE VIIA and TABLE VIIB in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 65.19 | mm | 1 | printed | TABLE VIIA and TABLE VIIB in text.md |
| f_3 | focal length | position 3 | 199.513 | mm | 0.798 | printed | TABLE VIIA and TABLE VIIB in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.19 | mm | 1 | printed | TABLE VIIA and TABLE VIIB in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D1 at the longest focal length is printed as 47.814. Used here: 40.315. With it the
  three spaces add up to 50.246 as at the two other positions, and the focal length and the back
  focal length come out as printed; with 47.814 the image is about 20 mm off. The same fault is in
  tables II to VII, so the printed D1 seems to count something else.
- The table was read by an AI from the text of the patent and traced before it was taken.
