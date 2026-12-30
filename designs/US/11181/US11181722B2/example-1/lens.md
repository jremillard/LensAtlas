# Projection zoom lens, 21 elements, 28.569 to 36.842 mm, f/2.5 to 2.607

- lens: US11181722B2/example-1
- source: US11181722B2
- example: Example 1, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.569 to 36.842
- f_number: 2.5 to 2.607
- half_field_deg: 38.412 to 31.528
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Konica Minolta from the patent "Projection optical system and projector".
It has 21 elements with spherical surfaces only. The focal length is 28.569 to 36.842 mm at f/2.5 to
2.607, with a half field of 38.412 to 31.528 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d16 | d18 | d23 | d30 | d42 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.569 | 2.5 | 38.412 | 9.624 | 54.149 | 5.349 | 64.863 | 4.484 |
| 2 | 32.401 | 2.546 | 34.897 | 11.631 | 43.093 | 14.398 | 52.231 | 17.117 |
| 3 | 36.842 | 2.607 | 31.528 | 10.151 | 34.805 | 24.166 | 39.296 | 30.052 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.745 | 8.8 | 1.72342 / 37.95 |  |
| 2 | 92.805 | 23.918 | air |  |
| 3 | 198.196 | 7.4 | 1.72342 / 37.95 |  |
| 4 | 96.138 | 36.719 | air |  |
| 5 | 188.676 | 16 | 1.834 / 37.16 |  |
| 6 | -636.148 | 7.465 | air |  |
| 7 | 144.583 | 5.4 | 1.7859 / 44.20 |  |
| 8 | 65.2 | 22.328 | air |  |
| 9 | -887.701 | 7 | 1.54072 / 47.23 |  |
| 10 | -250.936 | 3 | air |  |
| 11 | 150.918 | 4.6 | 1.7552 / 27.53 |  |
| 12 | 59.803 | 29.238 | air |  |
| 13 | 111.95 | 17.625 | 1.51633 / 64.14 |  |
| 14 | -75.115 | 0.3 | air |  |
| 15 | -229.097 | 3.8 | 1.497 / 81.61 |  |
| 16 | 78.639 | d16 | air |  |
| 17 | -169.902 | 3.2 | 1.497 / 81.61 |  |
| 18 | 169.902 | d18 | air |  |
| 19 | infinity | 15 | air |  |
| 20 | 362.065 | 7 | 1.51633 / 64.14 |  |
| 21 | -120.13 | 0.3 | air |  |
| 22 | 97.241 | 5.5 | 1.8061 / 40.93 |  |
| 23 | 325.567 | d23 | air |  |
| 24 | -166.224 | 3.2 | 1.437 / 95.10 |  |
| 25 | 83.459 | 12.174 | air |  |
| 26 | -111.289 | 3.2 | 1.437 / 95.10 |  |
| 27 | 111.289 | 4.325 | air |  |
| 28 | 112.121 | 8 | 1.53172 / 48.84 |  |
| 29 | -112.121 | 10 | air |  |
| 30 | infinity | d30 | air | stop |
| 31 | 106.816 | 8.926 | 1.497 / 81.61 |  |
| 32 | -106.816 | 8.593 | air |  |
| 33 | -81.444 | 2.8 | 1.883 / 40.80 |  |
| 34 | 120.116 | 15 | air |  |
| 35 | 218.273 | 9.018 | 1.497 / 81.61 |  |
| 36 | -126.621 | 0.3 | air |  |
| 37 | 145.993 | 11.968 | 1.437 / 95.10 |  |
| 38 | -100.13 | 0.6 | air |  |
| 39 | 247.968 | 3.3 | 1.883 / 40.80 |  |
| 40 | 67.312 | 2.485 | air |  |
| 41 | 71.838 | 10.432 | 1.437 / 95.10 |  |
| 42 | infinity | d42 | air |  |
| 43 | 112.466 | 8.834 | 1.497 / 81.61 |  |
| 44 | -555.33 | 20 | air |  |
| 45 | infinity | 116.5 | 1.5168 / 64.20 | plane plate |
| 46 | infinity | 5 | air |  |
| 47 | infinity | 3 | 1.48749 / 70.44 | plane plate |
| 48 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.569 | mm | 0.114 | printed | Table 1 |
| f_2 | focal length | position 2 | 32.401 | mm | 0.13 | printed | Table 1 |
| f_3 | focal length | position 3 | 36.842 | mm | 0.147 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
