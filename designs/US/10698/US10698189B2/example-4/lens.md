# Zoom lens, 11 elements, 69.3 to 294 mm, f/4.69 to 6.46

- lens: US10698189B2/example-4
- source: US10698189B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 69.3 to 294
- f_number: 4.69 to 6.46
- half_field_deg: 11.72 to 2.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and variable magnification optical system manufacturing method". It has 11 elements with
spherical surfaces only. The focal length is 69.3 to 294 mm at f/4.69 to 6.46, with a half field of
11.72 to 2.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 69.3 | 4.69 | 11.72 | 3.6 | 31.403 | 10.077 | 38.529662 |
| 2 | 104.5 | 4.75 | 7.64 | 29.972 | 25.592 | 12.375 | 39.033988 |
| 3 | 294 | 6.46 | 2.72 | 55.757 | 2 | 16.114 | 64.511764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88 | 5.386 | 1.5168 / 63.88 | element 1 |
| 2 | -470.597 | 0.2 | air |  |
| 3 | 116 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 38.4 | 7.368 | 1.5168 / 63.88 | element 3 |
| 5 | 262.431 | d5 | air |  |
| 6 | -115 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 18.736 | 4.257 | 1.80518 / 25.45 | element 5 |
| 8 | 75.513 | 2.005 | air |  |
| 9 | -53.736 | 1 | 1.801 / 34.92 | element 6 |
| 10 | 122 | d10 | air |  |
| 11 | 92.248 | 3.551 | 1.5168 / 63.88 | element 7 |
| 12 | -55.188 | d12 | air |  |
| 13 | 37.517 | 5.015 | 1.497 / 81.73 | element 8 |
| 14 | -37.517 | 1 | 1.72825 / 28.38 | element 9 |
| 15 | -271.936 | 4.5 | air |  |
| 16 | infinity | 40.717 | air | stop |
| 17 | 110.794 | 3.336 | 1.68893 / 31.16 | element 10 |
| 18 | -32.526 | 1.096 | air |  |
| 19 | -25.909 | 1 | 1.7725 / 49.62 | element 11 |
| 20 | 130 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 69.3 | mm | 0.277 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.53 | mm | 0.154 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 104.5 | mm | 0.418 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.04 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.52 | mm | 0.258 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
