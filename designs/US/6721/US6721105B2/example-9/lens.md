# Zoom lens, 14 elements, 9.17 to 69.07 mm, f/2.9 to 4.45

- lens: US6721105B2/example-9
- source: US6721105B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.17 to 69.07
- f_number: 2.9 to 4.45
- half_field_deg: 33.11 to 4.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 9.17 to 69.07 mm at f/2.9 to 4.45, with a half field of
33.11 to 4.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.17 | 2.9 | 33.11 | 1.6978 | 27.1095 | 6.2411 | 2.3722 | 1.032171 |
| 2 | 26.98 | 3.88 | 11.83 | 17.4661 | 11.226 | 1.3151 | 17.376 | 1.032145 |
| 3 | 69.07 | 4.45 | 4.88 | 30.9448 | 2.572 | 1.4085 | 24.4561 | 1.032028 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.4351 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 46.604 | 4.1 | 1.788 / 47.38 | element 2 |
| 3 | -1133.2893 | 0.1 | air |  |
| 4 | 33.8557 | 3.15 | 1.49782 / 82.52 | element 3 |
| 5 | 95.7487 | d5 | air |  |
| 6 | 108.3076 | 1.2 | 1.804 / 46.58 | element 4 |
| 7 | 10.0068 | 4.3 | air |  |
| 8 | -29.0221 | 0.9 | 1.72916 / 54.66 | element 5 |
| 9 | 21.5697 | 1.7 | 1.84666 / 23.78 | element 6 |
| 10 | 36.0418 | 0.7 | air |  |
| 11 | 22.213 | 2.1 | 1.84666 / 23.78 | element 7 |
| 12 | 133.939 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 19.0286 | 3.05 | 1.49782 / 82.52 | element 8 |
| 15 | -26.3022 | 0.2 | air |  |
| 16 | 14.4696 | 4.9 | 1.757 / 47.82 | element 9 |
| 17 | 43.2842 | 0.75 | air |  |
| 18 | -27.1397 | 0.9 | 1.68893 / 31.07 | element 10 |
| 19 | 15.2385 | d19 | air |  |
| 20 | 28.7363 | 0.9 | 1.83481 / 42.72 | element 11 |
| 21 | 10.1303 | 3.85 | 1.51823 / 58.96 | element 12 |
| 22 | -21.2189 | d22 | air |  |
| 23 | 27.6733 | 3 | 1.804 / 46.58 | element 13 |
| 24 | -78.346 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | 103.6796 | 5.564 | air |  |
| 26 | infinity | 2.76 | 1.51633 / 64.14 |  |
| 27 | infinity | 2.47 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.17 | mm | 0.0367 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.0326 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 26.98 | mm | 0.108 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0326 | mm | 0.0135 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 69.07 | mm | 0.276 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.0326 | mm | 0.0345 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
