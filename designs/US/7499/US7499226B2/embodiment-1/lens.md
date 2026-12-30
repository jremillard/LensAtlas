# Magnifying endoscope objective, 9 elements, 1.758 to 2.024 mm, f/7 to 7.3

- lens: US7499226B2/embodiment-1
- source: US7499226B2
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.758 to 2.024
- f_number: 7 to 7.3
- half_field_deg: 66.5
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Olympus Medical Systems Corp. from the patent "Magnifying
optical system for endoscope". It has 9 elements with spherical surfaces only. The focal length is
1.758 to 2.024 mm at f/7 to 7.3, with a half field of 66.5 degrees. It changes from the usual view
to a magnified view of a near object by moving one lens group. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1.758 | 7 | 66.5 | 16 | 0.16 | 2.56 |
| 2 | 1.959 | 7.2 | not given | 3.38 | 1.06 | 1.66 |
| 3 | 2.024 | 7.3 | not given | 2 | 1.72 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.883 / 40.78 | element 1 |
| 2 | 1.297 | 0.73 | air |  |
| 3 | infinity | 0.62 | 1.514 / 75 | plane plate |
| 4 | infinity | 1.13 | air |  |
| 5 | -8.3111 | 0.88 | 1.48749 / 70.23 | element 2 |
| 6 | -1.98 | 0.01 | air |  |
| 7 | 3.24 | 1.2 | 1.51633 / 64.14 | element 3 |
| 8 | -2.332 | 0.24 | 2.0033 / 28.27 | element 4 |
| 9 | -4.319 | d9 | air |  |
| 10 | infinity | 0.02 | air | stop |
| 11 | infinity | 0.28 | 1.48749 / 70.23 | element 5 |
| 12 | 1.257 | 0.52 | 1.5927 / 35.31 | element 6 |
| 13 | 1.927 | d13 | air |  |
| 14 | 4.593 | 1.08 | 1.48749 / 70.23 | element 7 |
| 15 | -5.372 | 0.02 | air |  |
| 16 | 3.767 | 1.19 | 1.51633 / 64.14 | element 8 |
| 17 | -4.774 | 0.42 | 1.92286 / 18.9 | element 9 |
| 18 | 52.579 | 0.29 | air |  |
| 19 | infinity | 0.4 | 1.52287 / 59.89 | plane plate |
| 20 | infinity | 0.56 | air |  |
| 21 | infinity | 2.75 | 1.51633 / 64.14 | plane plate |
| 22 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.758 | mm | 0.00703 | printed | data of embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.959 | mm | 0.00784 | printed | data of embodiment 1 in text.md |
| f_3 | focal length | position 3 | 2.024 | mm | 0.0081 | printed | data of embodiment 1 in text.md |
| magnification_3 | lateral magnification | position 3 | -0.71 |  | 0.012 | printed | data of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the indices are for the e line, but they are the catalogue values of the
  glasses at the d line (1.51633 / 64.14, 1.883 / 40.78). So the lens is entered at the d line.
- The image lies on the back of the last glass plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
