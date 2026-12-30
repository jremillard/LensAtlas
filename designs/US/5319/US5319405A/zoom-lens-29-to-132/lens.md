# Camera lens, 11 elements, 29.1 to 131.79 mm, f/3.5 to 8

- lens: US5319405A/zoom-lens-29-to-132
- source: US5319405A
- example: photographic lens, f 29.1 to 131.79, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 131.79
- f_number: 3.5 to 8
- half_field_deg: 36.63 to 9.32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 11 elements with
spherical surfaces only. The focal length is 29.1 to 131.79 mm at f/3.5 to 8, with a half field of
36.63 to 9.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 29.1 | 3.5 | 36.63 | 36.13 | 7.09 | 11.049441 |
| 2 | 58.62 | not given | not given | 13.64 | 3.93 | 31.166651 |
| 3 | 131.79 | 8 | 9.32 | 0.68 | 1.17 | 78.648712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.23 | 1.5 | 1.88300 / 40.8 | element 1 |
| 2 | 30.26 | 1.03 | air |  |
| 3 | 32.3 | 4.7 | 1.75604 / 25.0 | element 2 |
| 4 | 368.51 | d4 | air |  |
| 5 | 40780.69 | 2.2 | 1.49700 / 81.6 | element 3 |
| 6 | -48.77 | 0.16 | air |  |
| 7 | 37.49 | 3.14 | 1.51742 / 52.4 | element 4 |
| 8 | -46.08 | 1.05 | 1.84666 / 23.9 | element 5 |
| 9 | -304.46 | 0.5 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 14.4 | 3.7 | 1.61700 / 62.8 | element 6 |
| 12 | 61.65 | 3.2 | air |  |
| 13 | -167 | 2.09 | 1.83400 / 37.2 | element 7 |
| 14 | 14.08 | 1.26 | air |  |
| 15 | 28.67 | 2.67 | 1.62045 / 38.1 | element 8 |
| 16 | -34.36 | d16 | air |  |
| 17 | -48.96 | 3.08 | 1.59270 / 35.3 | element 9 |
| 18 | -18.59 | 2.5 | air |  |
| 19 | -17.89 | 1.23 | 1.72916 / 54.7 | element 10 |
| 20 | -64.69 | 4.45 | air |  |
| 21 | -17.2 | 1.23 | 1.48749 / 70.2 | element 11 |
| 22 | -37.62 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Photographic lens, f 29.1 to 131.79 in text.md |
| f_2 | focal length | position 2 | 58.62 | mm | 0.234 | printed | lens table of Photographic lens, f 29.1 to 131.79 in text.md |
| f_3 | focal length | position 3 | 131.79 | mm | 0.527 | printed | lens table of Photographic lens, f 29.1 to 131.79 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.03 | mm | 0.05 | printed | lens table of photographic lens, f 29.1 to 131.79 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.13 | mm | 0.125 | printed | lens table of photographic lens, f 29.1 to 131.79 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.55 | mm | 0.314 | printed | lens table of photographic lens, f 29.1 to 131.79 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
