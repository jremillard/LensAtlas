# Zoom lens, 10 elements, 79.861 to 199.65 mm, f/4.5

- lens: US4394072A/table-vi
- source: US4394072A
- example: TABLE VIA and TABLE VIB in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 79.861 to 199.65
- f_number: 4.5
- half_field_deg: 14 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film with four groups: a positive front group for focusing,
two negative groups that move for zooming and a positive rear group. The focal length is 79.86 to
199.7 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: between surfaces 14 and 15, in the middle of the space. The text puts the iris between these
  two lenses.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 79.861 | 4.5 | 14 | 2.5 | 22.573 | 33.722 | 55.92 |
| 2 | 134.77 | 4.5 | not given | 34.555 | 5.531 | 18.706 | 55.92 |
| 3 | 199.65 | 4.5 | 5.7 | 49.683 | 8.112 | 1 | 55.92 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.576 | 3.5 | 1.805 / 25.5 | element 1 |
| 2 | 44.684 | 1.972 | air |  |
| 3 | 46.026 | 8 | 1.517 / 64.2 | element 2 |
| 4 | -317.625 | d4 | air |  |
| 5 | -146.243 | 1.5 | 1.517 / 64.2 | element 3 |
| 6 | 103.458 | d6 | air |  |
| 7 | -93.56 | 1.5 | 1.62 / 60.3 | element 4 |
| 8 | 27.901 | 3 | 1.785 / 25.7 | element 5 |
| 9 | 59.343 | d9 | air |  |
| 10 | 147.878 | 4 | 1.517 / 64.2 | element 6 |
| 11 | -128.265 | 0.2 | air |  |
| 12 | 45.685 | 6.2 | 1.517 / 64.2 | element 7 |
| 13 | -35.57 | 1.5 | 1.785 / 25.7 | element 8 |
| 14 | -137.296 | 20.646 | air |  |
| 15 | -339.846 | 6 | 1.785 / 25.7 | element 9 |
| 16 | -56.094 | 18.339 | air |  |
| 17 | -28.316 | 1.5 | 1.785 / 25.7 | element 10 |
| 18 | -68.92 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 79.861 | mm | 0.319 | printed | TABLE VIA and TABLE VIB in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 55.92 | mm | 0.65 | printed | TABLE VIA and TABLE VIB in text.md |
| f_2 | focal length | position 2 | 134.77 | mm | 0.539 | printed | TABLE VIA and TABLE VIB in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 55.92 | mm | 0.65 | printed | TABLE VIA and TABLE VIB in text.md |
| f_3 | focal length | position 3 | 199.65 | mm | 0.799 | printed | TABLE VIA and TABLE VIB in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 55.92 | mm | 0.65 | printed | TABLE VIA and TABLE VIB in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D1 at the longest focal length is printed as 59.636. Used here: 49.683. With it the
  three spaces add up to 58.795 as at the two other positions, and the focal length and the back
  focal length come out as printed; with 59.636 the image is about 20 mm off. The same fault is in
  tables II to VII, so the printed D1 seems to count something else.
- The table was read by an AI from the text of the patent and traced before it was taken.
