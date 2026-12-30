# Zoom lens, 10 elements, 80.005 to 196.018 mm, f/4.5

- lens: US4394072A/table-ii
- source: US4394072A
- example: TABLE IIA and TABLE IIB in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80.005 to 196.018
- f_number: 4.5
- half_field_deg: 14 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film with four groups: a positive front group for focusing,
two negative groups that move for zooming and a positive rear group. The focal length is 80 to 196
mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: between surfaces 13 and 14, in the middle of the space. The text puts the iris between these
  two lenses.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d7 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 80.005 | 4.5 | 14 | 3.5 | 18.869 | 31.155 | 75.03 |
| 2 | 135.008 | 4.5 | not given | 32.409 | 4.5 | 16.616 | 75.03 |
| 3 | 196.018 | 4.5 | 5.7 | 43.638 | 8.386 | 1.5 | 75.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.143 | 3.5 | 1.785 / 25.7 | element 1 |
| 2 | 50.796 | 8 | 1.517 / 64.2 | element 2 |
| 3 | -424.888 | 0.35 | air |  |
| 4 | 138.883 | 4 | 1.517 / 64.2 | element 3 |
| 5 | 279.201 | d5 | air |  |
| 6 | -240.108 | 2.8 | 1.517 / 64.2 | element 4 |
| 7 | 93.515 | d7 | air |  |
| 8 | -81.076 | 1.8 | 1.717 / 48 | element 5 |
| 9 | 20.653 | 4.5 | 1.785 / 25.7 | element 6 |
| 10 | 64.103 | d10 | air |  |
| 11 | 32.581 | 8.5 | 1.569 / 56 | element 7 |
| 12 | -21.688 | 1.5 | 1.785 / 25.7 | element 8 |
| 13 | -108.157 | 13.343 | air |  |
| 14 | 346.679 | 5.446 | 1.785 / 25.7 | element 9 |
| 15 | -35.622 | 7.223 | air |  |
| 16 | -22.672 | 1.5 | 1.785 / 25.7 | element 10 |
| 17 | -68.521 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.005 | mm | 0.32 | printed | TABLE IIA and TABLE IIB in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 75.03 | mm | 0.65 | printed | TABLE IIA and TABLE IIB in text.md |
| f_2 | focal length | position 2 | 135.008 | mm | 0.54 | printed | TABLE IIA and TABLE IIB in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 75.03 | mm | 0.65 | printed | TABLE IIA and TABLE IIB in text.md |
| f_3 | focal length | position 3 | 196.018 | mm | 0.784 | printed | TABLE IIA and TABLE IIB in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 75.03 | mm | 0.65 | printed | TABLE IIA and TABLE IIB in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D1 at the longest focal length is printed as 51.938. Used here: 43.638. With it the
  three spaces add up to 53.524 as at the two other positions, and the focal length and the back
  focal length come out as printed; with 51.938 the image is about 20 mm off. The same fault is in
  tables II to VII, so the printed D1 seems to count something else.
- The table was read by an AI from the text of the patent and traced before it was taken.
