# Camera lens, 11 elements, 29 to 130 mm, f/3.5 to 8

- lens: US5319405A/numerical-example-1
- source: US5319405A
- example: Numerical Example 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 130
- f_number: 3.5 to 8
- half_field_deg: 36.7 to 9.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 11 elements with
spherical surfaces only. The focal length is 29 to 130 mm at f/3.5 to 8, with a half field of 36.7
to 9.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 36.7 | 27.49 | 11.81 | 5.675113 |
| 2 | 65 | not given | not given | 7.52 | 6.86 | 29.288441 |
| 3 | 130 | 8 | 9.45 | 0.96 | 1.16 | 77.951548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.07 | 1.5 | 1.88300 / 40.8 | element 1 |
| 2 | 29.44 | 1 | air |  |
| 3 | 31.42 | 4 | 1.75604 / 25.0 | element 2 |
| 4 | 357.03 | d4 | air |  |
| 5 | 39672.43 | 2.6 | 1.49700 / 81.6 | element 3 |
| 6 | -47.44 | 0.16 | air |  |
| 7 | 36.47 | 3.06 | 1.51742 / 52.4 | element 4 |
| 8 | -44.83 | 1.02 | 1.84666 / 23.9 | element 5 |
| 9 | -296.19 | 0.15 | air |  |
| 10 | 14.08 | 3.6 | 1.61700 / 62.8 | element 6 |
| 11 | 59.97 | 2.5 | air |  |
| 12 | infinity | 0.7 | air | stop |
| 13 | -162.46 | 2.04 | 1.83400 / 37.2 | element 7 |
| 14 | 13.69 | 1.22 | air |  |
| 15 | 27.89 | 2.6 | 1.62045 / 38.1 | element 8 |
| 16 | -33.64 | d16 | air |  |
| 17 | -47.63 | 3 | 1.59270 / 35.3 | element 9 |
| 18 | -18.09 | 2.44 | air |  |
| 19 | -17.4 | 1.2 | 1.72916 / 54.7 | element 10 |
| 20 | -62.93 | 4.33 | air |  |
| 21 | -16.74 | 1.2 | 1.48749 / 70.2 | element 11 |
| 22 | -36.6 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.5 | printed | lens table of Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | lens table of Numerical Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.7 | mm | 0.05 | printed | lens table of Numerical Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.35 | mm | 0.117 | printed | lens table of Numerical Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.05 | mm | 0.312 | printed | lens table of Numerical Example 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The first focal length is printed without decimals; the table gives 29.16 mm.
