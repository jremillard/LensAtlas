# Telephoto lens, 21 elements, 102.898 mm, f/4.62

- lens: US9857573B2/example-2
- source: US9857573B2
- example: Example 2, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.898
- f_number: 4.62
- half_field_deg: 7.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
21 elements with spherical surfaces only. The focal length is 102.898 mm at f/4.62, with a half
field of 7.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.99426 | 2.22 | 1.83481 / 42.72 | element 1 |
| 2 | 105.99457 | 8.37 | 1.497 / 81.54 | element 2 |
| 3 | -813.40013 | 0.15 | air |  |
| 4 | 96.96234 | 8.25 | 1.43875 / 94.66 | element 3 |
| 5 | -12541.90626 | 47.985 | air |  |
| 6 | -228.16128 | 3.72 | 1.60562 / 43.71 | element 4 |
| 7 | -38.90795 | 1 | 1.755 / 52.32 | element 5 |
| 8 | -80.70102 | 2.3 | air |  |
| 9 | -168.51961 | 1.01 | 1.59522 / 67.73 | element 6 |
| 10 | 24.91505 | 3.114 | 1.7847 / 26.29 | element 7 |
| 11 | 44.46548 | 2.958 | air |  |
| 12 | -68.97092 | 1 | 1.816 / 46.62 | element 8 |
| 13 | 198.22555 | 29.209 | air |  |
| 14 | 70.13675 | 5.34 | 1.58913 / 61.13 | element 9 |
| 15 | -44.50451 | 0.15 | air |  |
| 16 | 38.6817 | 6.653 | 1.497 / 81.54 | element 10 |
| 17 | -33.05588 | 1 | 1.90043 / 37.37 | element 11 |
| 18 | 138.23933 | 0.668 | air |  |
| 19 | 29.56207 | 6.76 | 1.58267 / 46.42 | element 12 |
| 20 | -27.52545 | 1 | 1.51742 / 52.43 | element 13 |
| 21 | 21.28674 | 2.738 | air |  |
| 22 | infinity | 11.087 | air | stop |
| 23 | 51.18087 | 3.962 | 1.497 / 81.54 | element 14 |
| 24 | -58.76135 | 0.287 | air |  |
| 25 | -41.01946 | 1 | 1.83481 / 42.72 | element 15 |
| 26 | -442.07391 | 0.15 | air |  |
| 27 | 40.21747 | 1.01 | 1.697 / 48.52 | element 16 |
| 28 | 20.72664 | 4.266 | 1.51742 / 52.43 | element 17 |
| 29 | -43.41757 | 7.254 | air |  |
| 30 | 117.47452 | 1 | 1.618 / 63.33 | element 18 |
| 31 | 16.99748 | 2.597 | air |  |
| 32 | 274.37374 | 1.01 | 1.497 / 81.54 | element 19 |
| 33 | 15.00523 | 4.204 | 1.6935 / 53.2 | element 20 |
| 34 | 46.29321 | 5.281 | air |  |
| 35 | -252.89772 | 3.324 | 1.54072 / 47.23 | element 21 |
| 36 | -48.70676 | 35.935 | air |  |
| 37 | infinity | 2.15 | 1.54763 / 54.99 |  |
| 38 | infinity | 0.7 | 1.49784 / 54.95 |  |
| 39 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.898 | mm | 0.412 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
