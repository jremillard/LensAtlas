# Zoom lens, 14 elements, 1 to 5.83 mm, f/1.4 to 2

- lens: US4696553A/table-1
- source: US4696553A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.83
- f_number: 1.4 to 2
- half_field_deg: 25.9 to 4.76
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a large zoom ratio". It has
14 elements with spherical surfaces only. The focal length is 1 to 5.83 mm at f/1.4 to 2, with a
half field of 25.9 to 4.76 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 25.9 | 0.054 | 1.999 | 0.126 | 1.153982 |
| 2 | 3.05 | not given | not given | 2.055 | 0.925 | 1.2 | 1.153698 |
| 3 | 5.83 | 2 | 4.76 | 2.715 | 0.184 | 1.941 | 1.151105 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.978 | 0.19 | 1.80518 / 25.4 | element 1 |
| 2 | 5.54 | 0.97 | 1.51633 / 64.1 | element 2 |
| 3 | -12.95 | 0.01 | air |  |
| 4 | 3.779 | 0.62 | 1.6968 / 55.5 | element 3 |
| 5 | 14.16 | d5 | air |  |
| 6 | 4.58 | 0.1 | 1.7725 / 49.6 | element 4 |
| 7 | 1.374 | 0.44 | air |  |
| 8 | -1.603 | 0.1 | 1.7725 / 49.6 | element 5 |
| 9 | 2.315 | 0.26 | 1.84666 / 23.9 | element 6 |
| 10 | -10.311 | d10 | air |  |
| 11 | 52.757 | 0.18 | 1.7725 / 49.6 | element 7 |
| 12 | -3.285 | 0.01 | air |  |
| 13 | 3.492 | 0.35 | 1.8061 / 40.9 | element 8 |
| 14 | -2.406 | 0.06 | 1.84666 / 23.9 | element 9 |
| 15 | 105.844 | d15 | air |  |
| 16 | infinity | 0.09 | air | stop |
| 17 | 1.748 | 0.31 | 1.6516 / 58.6 | element 10 |
| 18 | -1.414 | 0.09 | 1.8061 / 40.9 | element 11 |
| 19 | 2.885 | 0.01 | air |  |
| 20 | 1.073 | 0.22 | 1.6968 / 55.5 | element 12 |
| 21 | 1.192 | 0.13 | air |  |
| 22 | 1.956 | 0.09 | 1.84666 / 23.9 | element 13 |
| 23 | 0.969 | 0.31 | air |  |
| 24 | 4.794 | 0.26 | 1.834 / 37.2 | element 14 |
| 25 | -1.737 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 3.05 | mm | 0.012 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 5.83 | mm | 0.012 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1, with two or three decimals; the calculated focal
  lengths agree within 1 percent.
- The image moves when the fourth group moves; the last space of the table is the calculated image
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
