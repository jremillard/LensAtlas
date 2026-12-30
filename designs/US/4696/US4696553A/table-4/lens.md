# Zoom lens, 15 elements, 1 to 6.41 mm, f/1.4 to 2

- lens: US4696553A/table-4
- source: US4696553A
- example: TABLE 4 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6.41
- f_number: 1.4 to 2
- half_field_deg: 26.55 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a large zoom ratio". It has
15 elements with spherical surfaces only. The focal length is 1 to 6.41 mm at f/1.4 to 2, with a
half field of 26.55 to 4.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 26.55 | 0.139 | 1.569 | 0.297 | 1.182 | 0.9711878 |
| 2 | 3.21 | not given | not given | 2.152 | 1.086 | 1.526 | 0.436 | 0.9737736 |
| 3 | 6.41 | 2 | 4.5 | 2.596 | 0.114 | 2.842 | 0.091 | 0.9822619 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.503 | 0.18 | 1.80518 / 25.4 | element 1 |
| 2 | 3.898 | 1 | 1.51633 / 64.1 | element 2 |
| 3 | -8.368 | 0.01 | air |  |
| 4 | 3.594 | 0.45 | 1.6968 / 55.5 | element 3 |
| 5 | 6.631 | d5 | air |  |
| 6 | 13.096 | 0.09 | 1.7725 / 49.6 | element 4 |
| 7 | 1.366 | 0.34 | air |  |
| 8 | -2.808 | 0.09 | 1.7725 / 49.6 | element 5 |
| 9 | 1.396 | 0.36 | 1.84666 / 23.9 | element 6 |
| 10 | -7.638 | d10 | air |  |
| 11 | 2.34 | 0.55 | 1.7725 / 49.6 | element 7 |
| 12 | -1.606 | 0.09 | 1.84666 / 23.9 | element 8 |
| 13 | -13.579 | 0.09 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -1.79 | 0.09 | 1.7725 / 49.6 | element 9 |
| 16 | 29.506 | d16 | air |  |
| 17 | 15.695 | 0.36 | 1.6968 / 55.5 | element 10 |
| 18 | -2.547 | 0.01 | air |  |
| 19 | 2.956 | 0.36 | 1.6968 / 55.5 | element 11 |
| 20 | -33.467 | 0.01 | air |  |
| 21 | 2.159 | 0.32 | 1.6968 / 55.5 | element 12 |
| 22 | 5.737 | 0.31 | air |  |
| 23 | -2.844 | 0.09 | 1.80518 / 25.4 | element 13 |
| 24 | 2.891 | 0.18 | air |  |
| 25 | 20.02 | 0.36 | 1.51633 / 64.1 | element 14 |
| 26 | -5.733 | 0.01 | air |  |
| 27 | 2.588 | 0.36 | 1.51633 / 64.1 | element 15 |
| 28 | -2.716 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | TABLE 4 in text.md |
| f_2 | focal length | position 2 | 3.21 | mm | 0.012 | printed | TABLE 4 in text.md |
| f_3 | focal length | position 3 | 6.41 | mm | 0.012 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1, with two or three decimals; the calculated focal
  lengths agree within 1 percent.
- The image moves when the fourth group moves; the last space of the table is the calculated image
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
