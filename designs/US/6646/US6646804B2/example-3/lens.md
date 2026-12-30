# Zoom lens, 24 elements, 72.5 to 195 mm, f/2.9

- lens: US6646804B2/example-3
- source: US6646804B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 195
- f_number: 2.9
- half_field_deg: 17.1 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 24 elements with spherical surfaces only. The focal length is 72.5 to 195 mm at
f/2.9, with a half field of 17.1 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d20 | d25 | d45 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 2.9 | 17.1 | 0.15 | 11.6 | 31.55 | 6.29 | 52.86378 |
| 2 | 99.78 | 2.9 | not given | 11.76 | 12.71 | 23.97 | 1.16 | 52.861852 |
| 3 | 195 | 2.9 | 6.2 | 21.05 | 28.25 | 0.15 | 0.15 | 52.850279 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.784 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 99.862 | 0.19 | air |  |
| 3 | 100.245 | 8.93 | 1.497 / 81.5 | element 2 |
| 4 | -1100.443 | 0.15 | air |  |
| 5 | 112.074 | 6.54 | 1.497 / 81.5 | element 3 |
| 6 | 1249.374 | 0.15 | air |  |
| 7 | 92.103 | 7.22 | 1.497 / 81.5 | element 4 |
| 8 | 1027.264 | d8 | air |  |
| 9 | 593.222 | 1.5 | 1.51633 / 64.1 | element 5 |
| 10 | 152.422 | 1.32 | air |  |
| 11 | 482.806 | 3.25 | 1.84666 / 23.8 | element 6 |
| 12 | -250.113 | 1.5 | 1.62299 / 58.2 | element 7 |
| 13 | 94.822 | d13 | air |  |
| 14 | 261.447 | 1.4 | 1.7725 / 49.6 | element 8 |
| 15 | 41.132 | 4.57 | air |  |
| 16 | -125.838 | 1.4 | 1.48749 / 70.2 | element 9 |
| 17 | 44.165 | 4.62 | 1.84666 / 23.8 | element 10 |
| 18 | 777.63 | 2.9 | air |  |
| 19 | -52.946 | 1.4 | 1.69895 / 30.1 | element 11 |
| 20 | -227.139 | d20 | air |  |
| 21 | -8791.826 | 2.89 | 1.7725 / 49.6 | element 12 |
| 22 | -108.787 | 0.15 | air |  |
| 23 | 76.95 | 6.39 | 1.497 / 81.5 | element 13 |
| 24 | -55.536 | 1.45 | 1.834 / 37.2 | element 14 |
| 25 | -362.335 | d25 | air |  |
| 26 | 56.128 | 3.72 | 1.84666 / 23.8 | element 15 |
| 27 | 243.845 | 1 | air |  |
| 28 | infinity | 9.68 | air | stop |
| 29 | 54.942 | 3.44 | 1.804 / 46.6 | element 16 |
| 30 | 334.92 | 0 | air |  |
| 31 | 334.92 | 1.08 | 1.80518 / 25.4 | element 17 |
| 32 | 19.586 | 0 | air |  |
| 33 | 19.586 | 6.99 | 1.60311 / 60.6 | element 18 |
| 34 | -470.04 | 2.58 | air |  |
| 35 | 141.442 | 1.4 | 1.834 / 37.2 | element 19 |
| 36 | 44.284 | 2.28 | air |  |
| 37 | -116.282 | 1.4 | 1.61772 / 49.8 | element 20 |
| 38 | 24.567 | 4 | 1.84666 / 23.8 | element 21 |
| 39 | 41.388 | 4.15 | air |  |
| 40 | 103.965 | 9.35 | 1.6393 / 44.9 | element 22 |
| 41 | -24.368 | 0.15 | air |  |
| 42 | -24.765 | 1.2 | 1.83481 / 42.7 | element 23 |
| 43 | -61.808 | 12.91 | air |  |
| 44 | 60.361 | 5.5 | 1.7725 / 49.6 | element 24 |
| 45 | 170.89 | d45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 99.78 | mm | 0.399 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
