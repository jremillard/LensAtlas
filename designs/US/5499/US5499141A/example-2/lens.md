# Zoom lens, 11 elements, 39 to 111.6 mm, f/4.1 to 8.2

- lens: US5499141A/example-2
- source: US5499141A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 111.6
- f_number: 4.1 to 8.2
- half_field_deg: 29.9 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 39 to 111.6 mm at f/4.1 to 8.2, with a half field of 29.9 to 10.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.1 | 29.9 | 2.0201 | 1.7702 | 6.7939 | 14.669 | 9.42728 |
| 2 | 64.9 | 5.6 | 18.1 | 8.9776 | 4.6164 | 3.9477 | 7.7115 | 25.526735 |
| 3 | 111.6 | 8.2 | 10.8 | 15.3026 | 6.1977 | 2.3664 | 1.26 | 54.110795 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.8196 | 1.645 | 1.80518 / 25.35 | element 1 |
| 2 | 24.5032 | 0.633 | air |  |
| 3 | 24.8156 | 3.922 | 1.6228 / 57.03 | element 2 |
| 4 | 526.2988 | d4 | air |  |
| 5 | -182.2654 | 1.265 | 1.67025 / 57.53 | element 3 |
| 6 | 262.9587 | d6 | air |  |
| 7 | -25.9559 | 1.265 | 1.77279 / 49.45 | element 4 |
| 8 | 20.6272 | 2.91 | 1.7552 / 27.61 | element 5 |
| 9 | -156.255 | d9 | air |  |
| 10 | infinity | 1.898 | air | stop |
| 11 | 59.3285 | 2.024 | 1.62041 / 60.14 | element 6 |
| 12 | -74.4488 | 0.127 | air |  |
| 13 | 42.7619 | 3.289 | 1.5186 / 69.98 | element 7 |
| 14 | -11.731 | 1.518 | 1.80518 / 25.35 | element 8 |
| 15 | -20.1969 | d15 | air |  |
| 16 | -41.2914 | 2.783 | 1.7552 / 27.61 | element 9 |
| 17 | -20.5561 | 1.392 | air |  |
| 18 | -34.4616 | 1.518 | 1.7481 / 52.3 | element 10 |
| 19 | -123.6789 | 4.87 | air |  |
| 20 | -13.821 | 1.518 | 1.713 / 53.93 | element 11 |
| 21 | -57.1001 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.4291 | mm | 0.0377 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 64.9 | mm | 0.26 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.5311 | mm | 0.102 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 111.6 | mm | 0.446 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.1223 | mm | 0.216 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
