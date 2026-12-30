# Zoom lens, 10 elements, 79.977 to 199.775 mm, f/4.5

- lens: US4394072A/table-iii
- source: US4394072A
- example: TABLE IIIA and TABLE IIIB in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 79.977 to 199.775
- f_number: 4.5
- half_field_deg: 14 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film with four groups: a positive front group for focusing,
two negative groups that move for zooming and a positive rear group. The focal length is 79.98 to
199.8 mm at f/4.5.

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
| 1 | 79.977 | 4.5 | 14 | 2.538 | 17.66 | 33.546 | 73.46 |
| 2 | 134.948 | 4.5 | not given | 31.108 | 4 | 18.635 | 73.46 |
| 3 | 199.775 | 4.5 | 5.7 | 43.929 | 8.315 | 1.5 | 73.46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.898 | 3.5 | 1.785 / 25.7 | element 1 |
| 2 | 47.938 | 8 | 1.517 / 64.2 | element 2 |
| 3 | -472.407 | 0.35 | air |  |
| 4 | 128.7 | 4 | 1.517 / 64.2 | element 3 |
| 5 | 198.079 | d5 | air |  |
| 6 | -176.961 | 1.5 | 1.517 / 64.2 | element 4 |
| 7 | 82.431 | d7 | air |  |
| 8 | -91.809 | 1.5 | 1.72 / 50.3 | element 5 |
| 9 | 22.717 | 4 | 1.762 / 26.6 | element 6 |
| 10 | 83.346 | d10 | air |  |
| 11 | 30.913 | 8 | 1.531 / 62.1 | element 7 |
| 12 | -23.367 | 1.5 | 1.785 / 25.7 | element 8 |
| 13 | -116.769 | 12.859 | air |  |
| 14 | 142.709 | 5.446 | 1.785 / 25.7 | element 9 |
| 15 | -41.534 | 9.466 | air |  |
| 16 | -22.573 | 1.5 | 1.785 / 25.7 | element 10 |
| 17 | -76.322 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 79.977 | mm | 0.32 | printed | TABLE IIIA and TABLE IIIB in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 73.46 | mm | 0.65 | printed | TABLE IIIA and TABLE IIIB in text.md |
| f_2 | focal length | position 2 | 134.948 | mm | 0.54 | printed | TABLE IIIA and TABLE IIIB in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 73.46 | mm | 0.65 | printed | TABLE IIIA and TABLE IIIB in text.md |
| f_3 | focal length | position 3 | 199.775 | mm | 0.799 | printed | TABLE IIIA and TABLE IIIB in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 73.46 | mm | 0.65 | printed | TABLE IIIA and TABLE IIIB in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D1 at the longest focal length is printed as 52.432. Used here: 43.929. With it the
  three spaces add up to 53.744 as at the two other positions, and the focal length and the back
  focal length come out as printed; with 52.432 the image is about 20 mm off. The same fault is in
  tables II to VII, so the printed D1 seems to count something else.
- The table was read by an AI from the text of the patent and traced before it was taken.
