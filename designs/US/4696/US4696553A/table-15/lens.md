# Zoom lens, 17 elements, 1 to 6.07 mm, f/1.4 to 2

- lens: US4696553A/table-15
- source: US4696553A
- example: TABLE 15 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6.07
- f_number: 1.4 to 2
- half_field_deg: 26.55 to 4.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a large zoom ratio". It has
17 elements with spherical surfaces only. The focal length is 1 to 6.07 mm at f/1.4 to 2, with a
half field of 26.55 to 4.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 26.55 | 0.195 | 1.726 | 0.059 | 2.208 | 1.184112 |
| 2 | 3.12 | not given | not given | 1.341 | 0.58 | 2.259 | 1.153 | 1.188805 |
| 3 | 6.07 | 2 | 4.7 | 1.832 | 0.089 | 3.812 | 0.091 | 1.198806 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.638 | 0.18 | 1.80518 / 25.4 | element 1 |
| 2 | 4.344 | 0.59 | 1.51633 / 64.1 | element 2 |
| 3 | -10.699 | 0.01 | air |  |
| 4 | 5.02 | 0.27 | 1.6968 / 55.5 | element 3 |
| 5 | 18.938 | d5 | air |  |
| 6 | 8.375 | 0.09 | 1.7725 / 49.6 | element 4 |
| 7 | 1.695 | 0.51 | air |  |
| 8 | -2.082 | 0.09 | 1.713 / 53.8 | element 5 |
| 9 | 2.508 | 0.36 | 1.84666 / 23.9 | element 6 |
| 10 | -27.927 | d10 | air |  |
| 11 | 10.671 | 0.36 | 1.7725 / 49.6 | element 7 |
| 12 | -3.84 | 0.01 | air |  |
| 13 | 3.006 | 0.57 | 1.6968 / 55.5 | element 8 |
| 14 | -3.163 | 0.09 | 1.84666 / 23.9 | element 9 |
| 15 | 18.363 | 0.09 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -3.577 | 0.09 | 1.7725 / 49.6 | element 10 |
| 18 | 1.616 | 0.23 | 1.80518 / 25.4 | element 11 |
| 19 | 4.225 | d19 | air |  |
| 20 | -32.212 | 0.36 | 1.60311 / 60.7 | element 12 |
| 21 | -2.887 | 0.01 | air |  |
| 22 | 3.138 | 0.36 | 1.60311 / 60.7 | element 13 |
| 23 | 199.352 | 0.01 | air |  |
| 24 | 2.552 | 0.32 | 1.60311 / 60.7 | element 14 |
| 25 | 6.426 | 0.36 | air |  |
| 26 | -2.764 | 0.09 | 1.84666 / 23.9 | element 15 |
| 27 | 4.142 | 0.18 | air |  |
| 28 | 12.869 | 0.32 | 1.6968 / 55.5 | element 16 |
| 29 | -3.697 | 0.01 | air |  |
| 30 | 3.179 | 0.55 | 1.6968 / 55.5 | element 17 |
| 31 | -4.132 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | TABLE 15 in text.md |
| f_2 | focal length | position 2 | 3.12 | mm | 0.012 | printed | TABLE 15 in text.md |
| f_3 | focal length | position 3 | 6.07 | mm | 0.012 | printed | TABLE 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1, with two or three decimals; the calculated focal
  lengths agree within 1 percent.
- The image moves when the fourth group moves; the last space of the table is the calculated image
  distance.
- Radius R2 is printed as ".4.344", taken as 4.344.
- The table was read by an AI from the text of the patent and traced before it was taken.
