# Zoom lens, 20 elements, 72 to 194 mm, f/2.9

- lens: US11378789B2/example-6
- source: US11378789B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 194
- f_number: 2.9
- half_field_deg: 16.8 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus,
and method for producing variable power optical system". It has 20 elements with spherical surfaces
only. The focal length is 72 to 194 mm at f/2.9, with a half field of 16.8 to 6.17 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d27 | d34 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 2.9 | 16.805 | 1.521 | 62.155 | 3.012 | 16.469 | 54.023194 |
| 2 | 135 | 2.9 | 8.85 | 41.085 | 22.591 | 5.214 | 14.267 | 54.022613 |
| 3 | 194 | 2.9 | 6.17 | 62.676 | 1 | 3.012 | 16.469 | 54.023705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 305.688 | 2 | 2.001 / 29.12 | element 1 |
| 2 | 150.562 | 7.637 | 1.49782 / 82.57 | element 2 |
| 3 | -305.688 | 0.388 | air |  |
| 4 | 98.919 | 5.711 | 1.59319 / 67.9 | element 3 |
| 5 | 337.701 | d5 | air |  |
| 6 | 63.626 | 1.8 | 1.83481 / 42.73 | element 4 |
| 7 | 35.642 | 8.122 | air |  |
| 8 | -178.975 | 1.8 | 1.83481 / 42.73 | element 5 |
| 9 | 122.68 | 0.1 | air |  |
| 10 | 56.817 | 5.606 | 1.84666 / 23.78 | element 6 |
| 11 | -368.672 | 2.05 | air |  |
| 12 | -83.616 | 1.8 | 1.83481 / 42.73 | element 7 |
| 13 | 439.879 | d13 | air |  |
| 14 | 54.063 | 5.535 | 1.83481 / 42.73 | element 8 |
| 15 | 1523.725 | 3.217 | air |  |
| 16 | 35.572 | 5.147 | 1.49782 / 82.57 | element 9 |
| 17 | 94.772 | 2.445 | air |  |
| 18 | infinity | 4.024 | air | stop |
| 19 | 542.012 | 1.8 | 1.84666 / 23.78 | element 10 |
| 20 | 30.977 | 6.028 | air |  |
| 21 | -163.351 | 1.5 | 1.84666 / 23.78 | element 11 |
| 22 | 551.731 | 2.964 | 1.83481 / 42.73 | element 12 |
| 23 | -101.378 | 0.1 | air |  |
| 24 | 78.695 | 2.796 | 1.83481 / 42.73 | element 13 |
| 25 | 384.076 | 1.5 | air |  |
| 26 | 42.639 | 3.374 | 1.83481 / 42.73 | element 14 |
| 27 | 125.042 | d27 | air |  |
| 28 | -112.803 | 1.8 | 1.84666 / 23.78 | element 15 |
| 29 | -133.884 | 1.5 | air |  |
| 30 | -123.796 | 1.2 | 1.85026 / 32.35 | element 16 |
| 31 | 39.851 | 3.871 | air |  |
| 32 | 67.564 | 5.41 | 1.84666 / 23.78 | element 17 |
| 33 | -29.747 | 1.2 | 1.62588 / 35.72 | element 18 |
| 34 | 47.523 | d34 | air |  |
| 35 | 101.685 | 7.81 | 1.618 / 63.34 | element 19 |
| 36 | -33.877 | 0.1 | air |  |
| 37 | -36.492 | 1.8 | 1.85026 / 32.35 | element 20 |
| 38 | -90.596 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54 | mm | 0.216 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54 | mm | 0.216 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54 | mm | 0.216 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
