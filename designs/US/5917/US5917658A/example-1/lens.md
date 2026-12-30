# Zoom lens, 17 elements, 80.5 to 197.1 mm, f/2.88

- lens: US5917658A/example-1
- source: US5917658A
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80.5 to 197.1
- f_number: 2.88
- half_field_deg: 15.45 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 80.5 to 197.1 mm at f/2.88, with a half field of 15.45
to 6.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d19 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 80.5 | 2.88 | 15.45 | 3.974 | 13.626 | 29.967 | 13.215 | 41.393724 |
| 2 | 127.3 | 2.88 | 9.64 | 28.658 | 8.775 | 19.22 | 4.13 | 41.39504 |
| 3 | 197.1 | 2.88 | 6.17 | 44.6 | 8.25 | 2.22 | 5.708 | 41.396111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.8024 | 6.83 | 1.43875 / 94.97 | element 1 |
| 2 | -386.4399 | 0.1 | air |  |
| 3 | 83.5136 | 2.75 | 1.72825 / 28.46 | element 2 |
| 4 | 57.7648 | 11.874 | 1.497 / 81.61 | element 3 |
| 5 | 1495.9827 | d5 | air |  |
| 6 | -393.6668 | 1.7 | 1.7725 / 49.6 | element 4 |
| 7 | 104.0273 | 1.559 | air |  |
| 8 | 236.4773 | 1.9 | 1.72 / 43.7 | element 5 |
| 9 | 47.3727 | 8.215 | 1.84666 / 23.78 | element 6 |
| 10 | -139.3884 | 0.171 | air |  |
| 11 | -253.2278 | 1.65 | 1.72 / 43.7 | element 7 |
| 12 | 65.5645 | d12 | air |  |
| 13 | -58.4701 | 1.85 | 1.8061 / 40.95 | element 8 |
| 14 | -2555.6892 | d14 | air |  |
| 15 | -1749.6782 | 3.438 | 1.741 / 52.65 | element 9 |
| 16 | -113.581 | 0.12 | air |  |
| 17 | 91.7362 | 7.453 | 1.497 / 81.61 | element 10 |
| 18 | -58.7132 | 1.9 | 1.7847 / 26.3 | element 11 |
| 19 | -254.2326 | d19 | air |  |
| 20 | infinity | 1.58 | air | stop |
| 21 | 65.6537 | 6.721 | 1.7725 / 49.6 | element 12 |
| 22 | 863.4343 | 25.361 | air |  |
| 23 | -186.97 | 2 | 1.64769 / 33.8 | element 13 |
| 24 | 41.3985 | 0.12 | air |  |
| 25 | 29.3362 | 4.49 | 1.497 / 81.61 | element 14 |
| 26 | 73.4259 | 11.665 | air |  |
| 27 | 71.331 | 3.911 | 1.80518 / 25.43 | element 15 |
| 28 | -675.8988 | 16.93 | air |  |
| 29 | -23.6979 | 1.551 | 1.64769 / 33.8 | element 16 |
| 30 | -65.823 | 0.12 | air |  |
| 31 | 109.9586 | 3.268 | 1.801 / 34.97 | element 17 |
| 32 | -221.3749 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.5 | mm | 0.322 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 127.3 | mm | 0.509 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 197.1 | mm | 0.788 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
