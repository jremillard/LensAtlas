# Camera lens, 14 elements, 106.94 mm, f/2.06

- lens: US10139600B2/example-3
- source: US10139600B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 106.94
- f_number: 2.06
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 106.94 mm at f/2.06, with a half field
of 15.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.1353 | 3.4495 | 1.95375 / 32.32 | element 1 |
| 2 | 265.6927 | 0.1 | air |  |
| 3 | 99.4077 | 5.5109 | 1.55032 / 75.5 | element 2 |
| 4 | -630.137 | 0.3633 | air |  |
| 5 | infinity | 1.7116 | 1.56732 / 42.82 | element 3 |
| 6 | 52.9064 | 5.6714 | 1.883 / 39.22 | element 4 |
| 7 | 211.7495 | 1.3537 | air |  |
| 8 | infinity | 1.7018 | 1.60342 / 38.03 | element 5 |
| 9 | 28.9785 | 10.7364 | 1.55032 / 75.5 | element 6 |
| 10 | infinity | 5.9336 | air |  |
| 11 | infinity | 4.6727 | air | stop |
| 12 | -307.9404 | 3.5884 | 1.85896 / 22.73 | element 7 |
| 13 | -57.5212 | 1.2056 | 1.788 / 47.37 | element 8 |
| 14 | 49.417 | 17.7604 | air |  |
| 15 | -438.0952 | 5.7397 | 1.55032 / 75.5 | element 9 |
| 16 | -34.7529 | 1.5321 | 1.61293 / 37.01 | element 10 |
| 17 | -161.1969 | 0.1 | air |  |
| 18 | 48.7483 | 10.4064 | 1.59282 / 68.62 | element 11 |
| 19 | -76.6654 | 1.84 | 1.76182 / 26.52 | element 12 |
| 20 | 76.6654 | 9.4094 | air |  |
| 21 | 115.143 | 6.992 | 2.001 / 29.13 | element 13 |
| 22 | -92.0934 | 19.3196 | air |  |
| 23 | -38.2519 | 1.5635 | 1.5168 / 64.2 | element 14 |
| 24 | -140.3347 | 23.8233 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.0178 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 106.94 | mm | 0.428 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.95 | mm | 0.108 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
