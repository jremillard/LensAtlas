# Zoom lens, 13 elements, 1 to 6 mm, f/1.4 to 1.8

- lens: US4696553A/table-9
- source: US4696553A
- example: TABLE 9 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6
- f_number: 1.4 to 1.8
- half_field_deg: 26 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a large zoom ratio". It has
13 elements with spherical surfaces only. The focal length is 1 to 6 mm at f/1.4 to 1.8, with a half
field of 26 to 4.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d16 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 26 | 0.07 | 2.18 | 0.02 | 0.09 | 2.143986 |
| 2 | 2.31 | not given | not given | 1.14 | 1.12 | 1.08 | 0.37 | 1.863243 |
| 3 | 6 | 1.8 | 4.65 | 2.17 | 0.09 | 2.11 | 0.58 | 1.658801 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.655 | 0.18 | 1.80518 / 25.4 | element 1 |
| 2 | 3.697 | 0.95 | 1.51633 / 64.1 | element 2 |
| 3 | -40.568 | 0.01 | air |  |
| 4 | 2.631 | 0.56 | 1.6968 / 55.5 | element 3 |
| 5 | 5.902 | d5 | air |  |
| 6 | 11.689 | 0.09 | 1.816 / 46.6 | element 4 |
| 7 | 1.381 | 0.47 | air |  |
| 8 | -1.587 | 0.09 | 1.816 / 46.6 | element 5 |
| 9 | 5.293 | 0.34 | 1.92286 / 21.3 | element 6 |
| 10 | -4.247 | d10 | air |  |
| 11 | 12.109 | 0.31 | 1.713 / 53.8 | element 7 |
| 12 | -4.001 | 0.01 | air |  |
| 13 | 3.319 | 0.55 | 1.6968 / 55.5 | element 8 |
| 14 | -2.042 | 0.09 | 1.84666 / 23.9 | element 9 |
| 15 | -6.354 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 1.134 | 0.2 | 1.59551 / 39.2 | element 10 |
| 18 | 2.096 | 0.01 | air |  |
| 19 | 0.843 | 0.2 | 1.59551 / 39.2 | element 11 |
| 20 | 1.067 | 0.13 | air |  |
| 21 | 4.237 | 0.09 | 1.92286 / 21.3 | element 12 |
| 22 | 0.723 | 0.23 | air |  |
| 23 | 4.201 | 0.27 | 1.64769 / 33.8 | element 13 |
| 24 | -1.51 | -1.14 | air |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | TABLE 9 in text.md |
| f_2 | focal length | position 2 | 2.31 | mm | 0.012 | printed | TABLE 9 in text.md |
| f_3 | focal length | position 3 | 6 | mm | 0.012 | printed | TABLE 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of surface 24 is printed as -1.14 and surface 25 as a plane with nothing behind it.
  Both stay as printed; the image distance counts from that plane.
- All lengths are for a shortest focal length of 1, with two or three decimals; the calculated focal
  lengths agree within 1 percent.
- The image moves when the fourth group moves; the last space of the table is the calculated image
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
