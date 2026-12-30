# Zoom lens, 14 elements, 1 to 5.87 mm, f/1.4 to 2

- lens: US4696553A/table-2
- source: US4696553A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.87
- f_number: 1.4 to 2
- half_field_deg: 25.9 to 4.72
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a large zoom ratio". It has
14 elements with spherical surfaces only. The focal length is 1 to 5.87 mm at f/1.4 to 2, with a
half field of 25.9 to 4.72 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.4 | 25.9 | 0.054 | 1.753 | 0.027 | 1.033487 |
| 2 | 3.07 | not given | not given | 1.948 | 0.608 | 1.066 | 1.135049 |
| 3 | 5.87 | 2 | 4.72 | 2.809 | 0.088 | 1.859 | 0.8583939 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.491 | 0.18 | 1.80518 / 25.4 | element 1 |
| 2 | 4.13 | 0.97 | 1.51633 / 64.1 | element 2 |
| 3 | -21.455 | 0.01 | air |  |
| 4 | 3.771 | 0.62 | 1.6968 / 55.5 | element 3 |
| 5 | 20.465 | d5 | air |  |
| 6 | 3.542 | 0.1 | 1.7725 / 49.6 | element 4 |
| 7 | 1.357 | 0.39 | air |  |
| 8 | -1.566 | 0.1 | 1.7725 / 49.6 | element 5 |
| 9 | 1.72 | 0.31 | 1.84666 / 23.9 | element 6 |
| 10 | -26.845 | d10 | air |  |
| 11 | 11.271 | 0.22 | 1.7725 / 49.6 | element 7 |
| 12 | -5.926 | 0.01 | air |  |
| 13 | 9.056 | 0.34 | 1.7495 / 35.3 | element 8 |
| 14 | -1.237 | 0.09 | 1.84666 / 23.9 | element 9 |
| 15 | -2.946 | d15 | air |  |
| 16 | infinity | 0.09 | air | stop |
| 17 | 1.238 | 0.35 | 1.6516 / 58.6 | element 10 |
| 18 | -1.835 | 0.11 | 1.8061 / 40.9 | element 11 |
| 19 | 2.262 | 0.01 | air |  |
| 20 | 0.903 | 0.18 | 1.6968 / 55.5 | element 12 |
| 21 | 1.39 | 0.09 | air |  |
| 22 | 4.567 | 0.09 | 1.80518 / 25.4 | element 13 |
| 23 | 0.763 | 0.18 | air |  |
| 24 | 12.128 | 0.26 | 1.72342 / 38 | element 14 |
| 25 | -1.264 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 3.07 | mm | 0.012 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 5.87 | mm | 0.012 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1, with two or three decimals; the calculated focal
  lengths agree within 1 percent.
- The image moves when the fourth group moves; the last space of the table is the calculated image
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
