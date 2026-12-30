# Camera lens, 13 elements, 82.5 mm, f/1.829

- lens: US9829685B2/example-1
- source: US9829685B2
- example: Example 1, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82.5
- f_number: 1.829
- half_field_deg: 14.84
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Optical system and image pickup apparatus". It
has 13 elements with spherical surfaces only. The focal length is 82.5 mm at f/1.829, with a half
field of 14.84 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d8 |
|---|---|---|---|---|---|---|
| 1 | 82.5 | 1.829 | 14.84 | infinity | 3.831 | 11.874 |
| 2 | not given | not given | not given | 676.201 | 13.705 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.9943 | 3.949 | 1.83481 / 42.72 | element 1 |
| 2 | -1343.8273 | 0.2 | air |  |
| 3 | 50.9586 | 8.245 | 1.437 / 95.1 | element 2 |
| 4 | -151.4848 | 1.5 | 1.84666 / 23.78 | element 3 |
| 5 | -2724.2546 | d5 | air |  |
| 6 | -110.3115 | 2.8 | 1.84666 / 23.78 | element 4 |
| 7 | -64.832 | 1.5 | 1.5168 / 64.2 | element 5 |
| 8 | 40.7708 | d8 | air |  |
| 9 | 35.1699 | 7.463 | 1.83481 / 42.72 | element 6 |
| 10 | -309.4906 | 0.2 | air |  |
| 11 | 123.5636 | 5.324 | 1.497 / 81.61 | element 7 |
| 12 | -52.4842 | 1.3 | 1.64769 / 33.84 | element 8 |
| 13 | 22.4308 | 9.198 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 475.3063 | 1 | 1.6727 / 32.17 | element 9 |
| 16 | 102.2144 | 1.016 | air |  |
| 17 | 63.379 | 2.9 | 1.72916 / 54.67 | element 10 |
| 18 | 792.0189 | 4.876 | air |  |
| 19 | -24.9593 | 1.5 | 1.64769 / 33.84 | element 11 |
| 20 | 181.2022 | 6 | 1.83481 / 42.72 | element 12 |
| 21 | -35.717 | 1.236 | air |  |
| 22 | -203.9183 | 3 | 1.95375 / 32.32 | element 13 |
| 23 | -70.4915 | 40.387 | air |  |
| 24 | infinity | 2 | 1.5168 / 64.2 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.5 | mm | 0.33 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances are the printed ones, which count from the image plane, minus the length of
  the lens. With them the image stays in its plane.
