# Zoom lens, 13 elements, 71.4 to 294 mm, f/4.53 to 6.34

- lens: US10698189B2/example-2
- source: US10698189B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.53 to 6.34
- half_field_deg: 11.34 to 2.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and variable magnification optical system manufacturing method". It has 13 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.53 to 6.34, with a half field of
11.34 to 2.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.53 | 11.34 | 3 | 25.565 | 13.818 | 38.512303 |
| 2 | 105 | 4.54 | 7.6 | 27.049 | 21.031 | 14.86 | 38.710901 |
| 3 | 294 | 6.34 | 2.72 | 51.658 | 2 | 15.725 | 64.509352 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.514 | 5.5 | 1.5168 / 63.88 | element 1 |
| 2 | -590.674 | 0.642 | air |  |
| 3 | 118.266 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 37.8433 | 8 | 1.5168 / 63.88 | element 3 |
| 5 | 464.323 | d5 | air |  |
| 6 | -180.03 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 18.7396 | 3.789 | 1.80518 / 25.45 | element 5 |
| 8 | 47.3058 | 2.843 | air |  |
| 9 | -40.0856 | 1 | 1.7725 / 49.62 | element 6 |
| 10 | 426.1263 | d10 | air |  |
| 11 | 80.5313 | 3.897 | 1.5168 / 63.88 | element 7 |
| 12 | -54.0834 | d12 | air |  |
| 13 | 77.9117 | 4.895 | 1.48749 / 70.31 | element 8 |
| 14 | -30.8533 | 1 | 1.72825 / 28.38 | element 9 |
| 15 | -280.6767 | 0.2 | air |  |
| 16 | 35.5006 | 3.29 | 1.48749 / 70.31 | element 10 |
| 17 | 199.3937 | 2.336 | air |  |
| 18 | infinity | 34.528 | air | stop |
| 19 | 115.8527 | 1 | 1.7725 / 49.62 | element 11 |
| 20 | 18.2444 | 5 | 1.6727 / 32.19 | element 12 |
| 21 | -110.1987 | 4 | air |  |
| 22 | -24.6132 | 1 | 1.8061 / 40.97 | element 13 |
| 23 | -57.1535 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.51 | mm | 0.154 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.71 | mm | 0.155 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.52 | mm | 0.258 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
