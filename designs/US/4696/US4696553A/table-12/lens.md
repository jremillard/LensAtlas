# Zoom lens, 13 elements, 1 to 5.86 mm, f/1.4 to 2

- lens: US4696553A/table-12
- source: US4696553A
- example: TABLE 12 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.86
- f_number: 1.4 to 2
- half_field_deg: 26.55 to 4.87
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a large zoom ratio". It has
13 elements with spherical surfaces only. The focal length is 1 to 5.86 mm at f/1.4 to 2, with a
half field of 26.55 to 4.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 26.55 | 0.1 | 0.18 | 1.58 | 0.73 | 0.2173448 |
| 2 | 2.55 | not given | not given | 1.49 | 0.28 | 0.71 | 1.49 | 0.2208755 |
| 3 | 5.86 | 2 | 4.87 | 2.41 | 0.29 | 0.19 | 2.01 | 0.2262085 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.948 | 0.23 | 1.84666 / 23.9 | element 1 |
| 2 | 4.072 | 0.86 | 1.60311 / 60.7 | element 2 |
| 3 | -12.429 | 0.01 | air |  |
| 4 | 3.762 | 0.45 | 1.60311 / 60.7 | element 3 |
| 5 | 12.372 | d5 | air |  |
| 6 | 3.626 | 0.1 | 1.883 / 40.8 | element 4 |
| 7 | 1.154 | 0.6 | air |  |
| 8 | -1.09 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 1.712 | 0.45 | 1.84666 / 23.9 | element 6 |
| 10 | -2.917 | d10 | air |  |
| 11 | -1.701 | 0.1 | 1.6968 / 55.5 | element 7 |
| 12 | -6.44 | d12 | air |  |
| 13 | infinity | 0.12 | air | stop |
| 14 | 12.966 | 0.45 | 1.6968 / 55.5 | element 8 |
| 15 | -2.619 | 0.02 | air |  |
| 16 | 2.325 | 0.45 | 1.6968 / 55.5 | element 9 |
| 17 | -62.217 | 0.26 | air |  |
| 18 | -2.478 | 0.12 | 1.84666 / 23.9 | element 10 |
| 19 | -41.365 | 0.02 | air |  |
| 20 | 2.445 | 0.5 | 1.60311 / 60.7 | element 11 |
| 21 | -5.038 | 0.3 | air |  |
| 22 | 1.692 | 0.12 | 1.80518 / 25.4 | element 12 |
| 23 | 0.97 | 0.33 | air |  |
| 24 | 2.096 | 0.32 | 1.6968 / 55.5 | element 13 |
| 25 | 12.152 | d25 | air |  |
| 26 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.011 | printed | TABLE 12 in text.md |
| f_2 | focal length | position 2 | 2.55 | mm | 0.011 | printed | TABLE 12 in text.md |
| f_3 | focal length | position 3 | 5.86 | mm | 0.011 | printed | TABLE 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1, with two or three decimals; the calculated focal
  lengths agree within 1 percent.
- The image moves when the fourth group moves; the last space of the table is the calculated image
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
