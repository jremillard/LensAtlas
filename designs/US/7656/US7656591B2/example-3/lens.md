# Camera lens, 8 elements, 41.2 mm, f/2.89

- lens: US7656591B2/example-3
- source: US7656591B2
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 41.2
- f_number: 2.89
- half_field_deg: 36
- magnification: 0 to -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus lens system and image-taking device".
It has 8 elements with spherical surfaces only. The focal length is 41.2 mm at f/2.89, with a half
field of 36 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d8 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 41.2 | 2.89 | 36 | infinity | 0 | 1.01 | 7.01 | 55.997767 |
| 2 | not given | not given | not given | 72.2 | -0.5 | 6.66 | 1.36 | 76.550287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.878 | 2.5 | 1.7725 / 49.61 | element 1 |
| 2 | 26.109 | 6.5 | air |  |
| 3 | 137.175 | 3.8 | 1.75692 / 31.59 | element 2 |
| 4 | 1000 | d4 | air |  |
| 5 | 85.239 | 2 | 1.49782 / 82.56 | element 3 |
| 6 | 24.833 | 17 | air |  |
| 7 | 51.763 | 5 | 1.816 / 46.63 | element 4 |
| 8 | 149.355 | d8 | air |  |
| 9 | 74.6 | 5 | 1.72916 / 54.66 | element 5 |
| 10 | -50.076 | 3 | air |  |
| 11 | infinity | 4 | air | stop |
| 12 | -30.599 | 9.3 | 1.72825 / 28.46 | element 6 |
| 13 | 63.406 | 2 | air |  |
| 14 | -143.413 | 3.5 | 1.603 / 65.47 | element 7 |
| 15 | -28.542 | 0.1 | air |  |
| 16 | -465.372 | 3.5 | 1.7725 / 49.61 | element 8 |
| 17 | -53.935 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.5, like the distance of the image.
