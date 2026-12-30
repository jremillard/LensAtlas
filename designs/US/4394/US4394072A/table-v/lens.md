# Zoom lens, 10 elements, 80.005 to 196.012 mm, f/4.5

- lens: US4394072A/table-v
- source: US4394072A
- example: TABLE VA and TABLE VB in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80.005 to 196.012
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
| 1 | 80.005 | 4.5 | 14 | 3.5 | 18.954 | 30.498 | 77.19 |
| 2 | 135.008 | 4.5 | not given | 31.745 | 4.5 | 16.707 | 77.19 |
| 3 | 196.012 | 4.5 | 5.7 | 44.184 | 7.268 | 1.5 | 77.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.754 | 3.5 | 1.785 / 25.7 | element 1 |
| 2 | 51.376 | 8 | 1.517 / 64.2 | element 2 |
| 3 | -420.433 | 0.35 | air |  |
| 4 | 134.035 | 4 | 1.517 / 64.2 | element 3 |
| 5 | 259.541 | d5 | air |  |
| 6 | -177.941 | 2.8 | 1.517 / 64.2 | element 4 |
| 7 | 77.435 | d7 | air |  |
| 8 | -57.296 | 4.5 | 1.762 / 26.6 | element 5 |
| 9 | -21.372 | 1.8 | 1.694 / 53.3 | element 6 |
| 10 | 123.126 | d10 | air |  |
| 11 | 31.323 | 8.5 | 1.569 / 56 | element 7 |
| 12 | -21.549 | 1.5 | 1.785 / 26.1 | element 8 |
| 13 | -112.601 | 13.013 | air |  |
| 14 | 350.487 | 5.446 | 1.785 / 25.7 | element 9 |
| 15 | -34.561 | 6.956 | air |  |
| 16 | -21.836 | 1.5 | 1.785 / 25.7 | element 10 |
| 17 | -74.15 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.005 | mm | 0.32 | printed | TABLE VA and TABLE VB in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 77.19 | mm | 0.65 | printed | TABLE VA and TABLE VB in text.md |
| f_2 | focal length | position 2 | 135.008 | mm | 0.54 | printed | TABLE VA and TABLE VB in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 77.19 | mm | 0.65 | printed | TABLE VA and TABLE VB in text.md |
| f_3 | focal length | position 3 | 196.012 | mm | 0.784 | printed | TABLE VA and TABLE VB in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 77.19 | mm | 0.65 | printed | TABLE VA and TABLE VB in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D1 at the longest focal length is printed as 52.485. Used here: 44.184. With it the
  three spaces add up to 52.952 as at the two other positions, and the focal length and the back
  focal length come out as printed; with 52.485 the image is about 20 mm off. The same fault is in
  tables II to VII, so the printed D1 seems to count something else.
- The table was read by an AI from the text of the patent and traced before it was taken.
