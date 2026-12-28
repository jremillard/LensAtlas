# Zoom lens, 14 elements, 92.73 to 64.27 mm, f/2.88 to 5.77

- lens: US9063253B2/embodiment-8
- source: US9063253B2
- example: Embodiment 8, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 92.73 to 64.27
- f_number: 2.88 to 5.77
- half_field_deg: 13.11 to 4.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Imaging lens". It has 14 elements with spherical
surfaces only. The focal length is 92.73 to 64.27 mm at f/2.88 to 5.77, with a half field of 13.11
to 4.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d13 | d14 | d16 | d19 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 92.73 | 2.88 | 13.11 | infinity | 1.2001 | 19.9758 | 14.5889 | 6.4281 | 2.1476 | 2.352 |
| 2 | 81.26 | 4.43 | 7.73 | 214.241 | 9.6636 | 11.5123 | 9.1257 | 1.4208 | 12.6181 | 2.3642 |
| 3 | 64.27 | 5.77 | 4.02 | 138.764 | 19.0827 | 2.0933 | 1.7 | 1.3855 | 20.079 | 2.2847 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.2099 | 5.45 | 1.72 / 50.23 | element 1 |
| 2 | -137.3248 | 0.15 | air |  |
| 3 | 63.1705 | 7.45 | 1.437 / 95.1 | element 2 |
| 4 | -94.534 | 1.2 | 1.84666 / 23.78 | element 3 |
| 5 | 1050.8885 | 0.15 | air |  |
| 6 | 41.6835 | 4.4 | 1.437 / 95.1 | element 4 |
| 7 | 221.2241 | d7 | air |  |
| 8 | 162.625 | 1.2 | 1.816 / 46.62 | element 5 |
| 9 | 32.8151 | 5.0267 | air |  |
| 10 | -46.0876 | 1 | 1.48749 / 70.24 | element 6 |
| 11 | 40.0762 | 3.5037 | air |  |
| 12 | 61.5513 | 3 | 1.84666 / 23.78 | element 7 |
| 13 | -2237.7282 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 317.4338 | 3.2 | 1.59282 / 68.62 | element 8 |
| 16 | -80.716 | d16 | air |  |
| 17 | 105.292 | 0.9 | 1.72825 / 28.46 | element 9 |
| 18 | 29.5764 | 6.5 | 1.6779 / 55.35 | element 10 |
| 19 | -95.3679 | d19 | air |  |
| 20 | 388.5153 | 0.9 | 1.58913 / 61.13 | element 11 |
| 21 | 22.7413 | 2.7 | 1.80518 / 25.42 | element 12 |
| 22 | 30.5439 | 10.0791 | air |  |
| 23 | 41.1691 | 4.9 | 1.72 / 50.23 | element 13 |
| 24 | -190.284 | 5.7513 | air |  |
| 25 | -79.9676 | 1.2 | 1.84666 / 23.78 | element 14 |
| 26 | 117.604 | 43.4987 | air |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 92.73 | mm | 0.371 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 81.26 | mm | 0.325 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 64.27 | mm | 0.257 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.
- Positions 2 and 3 are the close-ups at 0.5x and 1.0x. Their object distances are not printed; they
  are computed from the printed distances and give magnifications of 0.50 and 1.01.
