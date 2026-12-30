# Zoom lens, 13 elements, 1 to 5.92 mm, f/1.4

- lens: US4720180A/table-3
- source: US4720180A
- example: TABLE 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.92
- f_number: 1.4
- half_field_deg: 26.55 to 4.83
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High magnification range zoom lens". It has
13 elements with spherical surfaces only. The focal length is 1 to 5.92 mm at f/1.4, with a half
field of 26.55 to 4.83 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 26.55 | 0.06 | 2.14 | 0.5 | 0.6744795 |
| 2 | 2.74 | 1.4 | not given | 2.19 | 0.87 | 0.26 | 0.9155132 |
| 3 | 5.92 | 1.4 | 4.83 | 3.42 | 0.14 | 0.62 | 0.5568048 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.691 | 0.2 | 1.80518 / 25.4 | element 1 |
| 2 | 5.081 | 1 | 1.51633 / 64.1 | element 2 |
| 3 | -14.585 | 0.01 | air |  |
| 4 | 3.876 | 0.64 | 1.6968 / 55.5 | element 3 |
| 5 | 12.945 | d5 | air |  |
| 6 | 21.285 | 0.1 | 1.7725 / 49.6 | element 4 |
| 7 | 1.483 | 0.37 | air |  |
| 8 | -1.706 | 0.1 | 1.7725 / 49.6 | element 5 |
| 9 | 2.426 | 0.27 | 1.84666 / 23.9 | element 6 |
| 10 | -5.315 | d10 | air |  |
| 11 | 58.698 | 0.27 | 1.7725 / 49.6 | element 7 |
| 12 | -6.617 | 0.01 | air |  |
| 13 | 3.194 | 0.38 | 1.7859 / 44.2 | element 8 |
| 14 | -4.195 | 0.09 | 1.84666 / 23.9 | element 9 |
| 15 | 13.585 | 0.09 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 1.382 | 0.36 | 1.6516 / 58.6 | element 10 |
| 18 | 5.021 | 0.01 | air |  |
| 19 | 0.926 | 0.32 | 1.60311 / 60.7 | element 11 |
| 20 | 2.034 | 0.14 | air |  |
| 21 | 4.183 | 0.09 | 1.84666 / 23.9 | element 12 |
| 22 | 0.617 | 0.36 | air |  |
| 23 | 1.152 | 0.36 | 1.62004 / 36.3 | element 13 |
| 24 | -7.925 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE 3 in text.md |
| f_2 | focal length | position 2 | 2.74 | mm | 0.011 | printed | TABLE 3 in text.md |
| f_3 | focal length | position 3 | 5.92 | mm | 0.0237 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1.
- The third group moves too, so the image distance changes; the last space is the calculated one.
- The table was read by an AI from the text of the patent and traced before it was taken.
