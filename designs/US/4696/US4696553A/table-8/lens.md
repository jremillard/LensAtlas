# Zoom lens, 14 elements, 1 to 5.99 mm, f/1.4 to 2

- lens: US4696553A/table-8
- source: US4696553A
- example: TABLE 8 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.99
- f_number: 1.4 to 2
- half_field_deg: 26.55 to 4.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a large zoom ratio". It has
14 elements with spherical surfaces only. The focal length is 1 to 5.99 mm at f/1.4 to 2, with a
half field of 26.55 to 4.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d14 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 26.55 | 0.11 | 0.37 | 0.58 | 1.82 | 0.3717676 |
| 2 | 2.35 | not given | not given | 1.2 | 0.78 | 0.17 | 0.96 | 1.233665 |
| 3 | 5.99 | 2 | 4.75 | 2.12 | 0.77 | 0.18 | 0.25 | 1.934543 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.513 | 0.23 | 1.84666 / 23.9 | element 1 |
| 2 | 3.826 | 0.77 | 1.51633 / 64.1 | element 2 |
| 3 | -7.757 | 0.01 | air |  |
| 4 | 2.56 | 0.36 | 1.60311 / 60.7 | element 3 |
| 5 | 5.411 | d5 | air |  |
| 6 | 3.854 | 0.1 | 1.883 / 40.8 | element 4 |
| 7 | 1.259 | 0.52 | air |  |
| 8 | -1.532 | 0.1 | 1.63854 / 55.4 | element 5 |
| 9 | 1.134 | 0.36 | 1.84666 / 23.9 | element 6 |
| 10 | -23.334 | d10 | air |  |
| 11 | -1.079 | 0.1 | 1.6968 / 55.5 | element 7 |
| 12 | -1.766 | d12 | air |  |
| 13 | 22.064 | 0.14 | 1.60311 / 60.7 | element 8 |
| 14 | 6.474 | d14 | air |  |
| 15 | infinity | 0.02 | air | stop |
| 16 | 6.823 | 0.5 | 1.6968 / 55.5 | element 9 |
| 17 | -3.161 | 0.02 | air |  |
| 18 | 3.266 | 0.36 | 1.60311 / 60.7 | element 10 |
| 19 | -55.644 | 0.25 | air |  |
| 20 | -2.706 | 0.12 | 1.84666 / 23.9 | element 11 |
| 21 | -9.724 | 0.02 | air |  |
| 22 | 2.779 | 0.45 | 1.6968 / 55.5 | element 12 |
| 23 | -12.375 | 0.58 | air |  |
| 24 | 2.53 | 0.12 | 1.80518 / 25.4 | element 13 |
| 25 | 1.176 | 0.48 | air |  |
| 26 | 2.021 | 0.32 | 1.6968 / 55.5 | element 14 |
| 27 | 25.408 | 0.64 | air |  |
| 28 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | TABLE 8 in text.md |
| f_2 | focal length | position 2 | 2.35 | mm | 0.012 | printed | TABLE 8 in text.md |
| f_3 | focal length | position 3 | 5.99 | mm | 0.012 | printed | TABLE 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1, with two or three decimals; the calculated focal
  lengths agree within 1 percent.
- The image moves when the fourth group moves; the last space of the table is the calculated image
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
