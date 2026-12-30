# Camera lens, 9 elements, 41.2 mm, f/2.89

- lens: US7656591B2/example-2
- source: US7656591B2
- example: Example 2, in text.md
- type: camera lens
- elements: 9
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
It has 9 elements with spherical surfaces only. The focal length is 41.2 mm at f/2.89, with a half
field of 36 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | object distance | magnification | d4 | d9 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 41.2 | 2.89 | 36 | infinity | 0 | 1.01 | 7.01 | 56.499139 |
| 2 | not given | not given | not given | 74 | -0.5 | 7.58 | 0.44 | 78.420176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.182 | 2.5 | 1.7725 / 49.61 | element 1 |
| 2 | 33.485 | 5.8 | air |  |
| 3 | 102.661 | 4 | 1.75692 / 31.59 | element 2 |
| 4 | -913.364 | d4 | air |  |
| 5 | 88.128 | 2 | 1.49782 / 82.56 | element 3 |
| 6 | 21.965 | 17 | air |  |
| 7 | 43.206 | 4.5 | 1.816 / 46.63 | element 4 |
| 8 | 628.34 | 2 | 1.57501 / 41.49 | element 5 |
| 9 | 59.241 | d9 | air |  |
| 10 | 59.135 | 5 | 1.603 / 65.47 | element 6 |
| 11 | -43.39 | 3 | air |  |
| 12 | infinity | 4 | air | stop |
| 13 | -28.586 | 9 | 1.71736 / 29.52 | element 7 |
| 14 | 72.203 | 2 | air |  |
| 15 | -101.563 | 3.5 | 1.49782 / 82.56 | element 8 |
| 16 | -26.164 | 0.1 | air |  |
| 17 | 686.431 | 3.5 | 1.83481 / 42.72 | element 9 |
| 18 | -55.148 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.5, like the distance of the image.
