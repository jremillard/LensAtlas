# Enlarging lens, 7 elements, 44.53 mm, f/4.2

- lens: US5724191A/table-2
- source: US5724191A
- example: Table 2 in text.md
- type: enlarging lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.53
- f_number: 4.2
- half_field_deg: 16.98
- wavelength_um: 0.5876
- reading: AI

## Description

A enlarging lens by Eastman Kodak Company from the patent "Enlarging lens with a large working
distance". It has 7 elements with spherical surfaces only. The focal length is 44.53 mm at f/4.2,
with a half field of 16.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.7879 | 6.28 | 1.517 / 64.2 | element 1 |
| 2 | 17.7473 | 8.625 | air |  |
| 3 | 25.923 | 2.65 | 1.735 / 41.6 | element 2 |
| 4 | 95.566 | 0.202 | air |  |
| 5 | 19.915 | 4.71 | 1.62 / 36.4 | element 3 |
| 6 | 9.0102 | 2.916 | 1.618 / 55.1 | element 4 |
| 7 | 14.0564 | 5.194 | air |  |
| 8 | infinity | 1.967 | air | stop |
| 9 | -16.7129 | 1.3 | 1.613 / 44.3 | element 5 |
| 10 | 18.3042 | 4.128 | 1.62 / 63.5 | element 6 |
| 11 | -18.3042 | 0.2 | air |  |
| 12 | 88.4664 | 2.56 | 1.62 / 60.3 | element 7 |
| 13 | -43.6405 | 44.94 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.53 | mm | 0.178 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 44.94 | mm | 0.26718 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
