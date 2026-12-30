# Zoom lens, 13 elements, 1 to 5.4 mm, f/1.4 to 2

- lens: US4696553A/table-10
- source: US4696553A
- example: TABLE 10 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.4
- f_number: 1.4 to 2
- half_field_deg: 26.55 to 5.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a large zoom ratio". It has
13 elements with spherical surfaces only. The focal length is 1 to 5.4 mm at f/1.4 to 2, with a half
field of 26.55 to 5.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d16 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 26.55 | 0.03 | 2.27 | 0.09 | 0.04 | 1.029497 |
| 2 | 2.3 | not given | not given | 1.12 | 1.18 | 1.18 | 0.24 | 0.8249233 |
| 3 | 5.4 | 2 | 5.3 | 2.21 | 0.09 | 1.74 | 0.09 | 1.491533 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.539 | 0.2 | 1.80518 / 25.4 | element 1 |
| 2 | 6.542 | 0.75 | 1.51633 / 64.1 | element 2 |
| 3 | -7.155 | 0.01 | air |  |
| 4 | 4.207 | 0.55 | 1.51633 / 64.1 | element 3 |
| 5 | 16.468 | d5 | air |  |
| 6 | 3.194 | 0.1 | 1.7725 / 49.6 | element 4 |
| 7 | 1.244 | 0.46 | air |  |
| 8 | -1.244 | 0.1 | 1.7725 / 49.6 | element 5 |
| 9 | 2.212 | 0.32 | 1.84666 / 23.9 | element 6 |
| 10 | -4.498 | d10 | air |  |
| 11 | 9.376 | 0.27 | 1.7725 / 49.6 | element 7 |
| 12 | -4.661 | 0.01 | air |  |
| 13 | 2.879 | 0.55 | 1.7725 / 49.6 | element 8 |
| 14 | -1.635 | 0.09 | 1.84666 / 23.9 | element 9 |
| 15 | -24.739 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 2.143 | 0.27 | 1.51633 / 64.1 | element 10 |
| 18 | -4.722 | 0.09 | 1.7495 / 35.3 | element 11 |
| 19 | 3.35 | 0.51 | air |  |
| 20 | 0.948 | 0.09 | 1.80518 / 25.4 | element 12 |
| 21 | 0.823 | 0.18 | air |  |
| 22 | 2.369 | 0.36 | 1.64769 / 33.8 | element 13 |
| 23 | -8.949 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | TABLE 10 in text.md |
| f_2 | focal length | position 2 | 2.3 | mm | 0.012 | printed | TABLE 10 in text.md |
| f_3 | focal length | position 3 | 5.4 | mm | 0.012 | printed | TABLE 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1, with two or three decimals; the calculated focal
  lengths agree within 1 percent.
- The image moves when the fourth group moves; the last space of the table is the calculated image
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
