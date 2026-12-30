# Zoom lens, 10 elements, 80.02 to 193.905 mm, f/4.5

- lens: US4394072A/table-i
- source: US4394072A
- example: TABLE IA and TABLE IB in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80.02 to 193.905
- f_number: 4.5
- half_field_deg: 14 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film with four groups: a positive front group for focusing,
two negative groups that move for zooming and a positive rear group. The focal length is 80.02 to
193.9 mm at f/4.5.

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
| 1 | 80.02 | 4.5 | 14 | 3.12 | 10 | 48.109 | 69.1 |
| 2 | 135.392 | 4.5 | not given | 29.93 | 7.914 | 23.361 | 69.1 |
| 3 | 193.905 | 4.5 | 5.8 | 34.13 | 25.583 | 1.5 | 69.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.696 | 3 | 1.785 / 25.7 | element 1 |
| 2 | 56.586 | 9 | 1.517 / 64.2 | element 2 |
| 3 | -645.055 | 0.35 | air |  |
| 4 | 177.622 | 3.4 | 1.517 / 64.2 | element 3 |
| 5 | 478.244 | d5 | air |  |
| 6 | -349.635 | 2.8 | 1.517 / 64.2 | element 4 |
| 7 | 152.834 | d7 | air |  |
| 8 | -96.724 | 1.8 | 1.658 / 50.9 | element 5 |
| 9 | 26.756 | 4.5 | 1.785 / 25.7 | element 6 |
| 10 | 60.178 | d10 | air |  |
| 11 | 29.226 | 8.5 | 1.569 / 56 | element 7 |
| 12 | -26.067 | 1.5 | 1.785 / 25.7 | element 8 |
| 13 | -295.353 | 14.002 | air |  |
| 14 | 276.742 | 3.6 | 1.785 / 25.7 | element 9 |
| 15 | -36.733 | 6.452 | air |  |
| 16 | -21.177 | 1.5 | 1.673 / 32.2 | element 10 |
| 17 | -136.403 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.02 | mm | 0.32 | printed | TABLE IA and TABLE IB in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 69.1 | mm | 0.65 | printed | TABLE IA and TABLE IB in text.md |
| f_2 | focal length | position 2 | 135.392 | mm | 0.542 | printed | TABLE IA and TABLE IB in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 69.1 | mm | 0.65 | printed | TABLE IA and TABLE IB in text.md |
| f_3 | focal length | position 3 | 193.905 | mm | 0.776 | printed | TABLE IA and TABLE IB in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 69.1 | mm | 0.65 | printed | TABLE IA and TABLE IB in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
