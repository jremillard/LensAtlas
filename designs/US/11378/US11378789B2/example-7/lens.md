# Zoom lens, 20 elements, 72 to 194 mm, f/2.9

- lens: US11378789B2/example-7
- source: US11378789B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 194
- f_number: 2.9
- half_field_deg: 16.85 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus,
and method for producing variable power optical system". It has 20 elements with spherical surfaces
only. The focal length is 72 to 194 mm at f/2.9, with a half field of 16.85 to 6.17 degrees. The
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d22 | d27 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 2.9 | 16.85 | 2.362 | 56.484 | 0.571 | 10.219 | 1.5 | 54.022878 |
| 2 | 135 | 2.9 | 8.885 | 38.535 | 20.311 | 0.751 | 8.427 | 3.112 | 54.022434 |
| 3 | 194 | 2.9 | 6.17 | 57.846 | 1 | 0.4 | 10.39 | 1.5 | 54.022758 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.217 | 2 | 1.71736 / 29.57 | element 1 |
| 2 | 104.417 | 7.637 | 1.49782 / 82.57 | element 2 |
| 3 | -2092.173 | 0.1 | air |  |
| 4 | 112.007 | 6.134 | 1.59319 / 67.9 | element 3 |
| 5 | 1164.045 | d5 | air |  |
| 6 | 63.157 | 1.8 | 1.85026 / 32.35 | element 4 |
| 7 | 34.56 | 8.096 | air |  |
| 8 | -115.209 | 1.8 | 1.59319 / 67.9 | element 5 |
| 9 | 110.406 | 0.1 | air |  |
| 10 | 52.334 | 5.333 | 1.84666 / 23.78 | element 6 |
| 11 | -8886.035 | 2.187 | air |  |
| 12 | -88.86 | 1.8 | 1.788 / 47.35 | element 7 |
| 13 | 207.358 | d13 | air |  |
| 14 | 95.395 | 3.759 | 2.00069 / 25.46 | element 8 |
| 15 | -2800.83 | 0.1 | air |  |
| 16 | 47.756 | 3.817 | 1.734 / 51.51 | element 9 |
| 17 | 95.816 | 8.59 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 180.046 | 1.8 | 1.902 / 25.26 | element 10 |
| 20 | 33.85 | 1.911 | air |  |
| 21 | 58.38 | 3.548 | 1.816 / 46.59 | element 11 |
| 22 | 394.711 | d22 | air |  |
| 23 | 93.269 | 6.62 | 1.70154 / 41.02 | element 12 |
| 24 | -33.861 | 1.8 | 2.001 / 29.12 | element 13 |
| 25 | -218.531 | 0.1 | air |  |
| 26 | 46.267 | 5.899 | 1.49782 / 82.57 | element 14 |
| 27 | -64.616 | d27 | air |  |
| 28 | -485.482 | 1.8 | 1.84666 / 23.8 | element 15 |
| 29 | 42.126 | 4.733 | air |  |
| 30 | -162.582 | 1.2 | 1.79504 / 28.69 | element 16 |
| 31 | 133.214 | 2.639 | air |  |
| 32 | -291.694 | 4.59 | 1.84666 / 23.8 | element 17 |
| 33 | -26.915 | 1.2 | 1.68893 / 31.16 | element 18 |
| 34 | 95.843 | 7.845 | air |  |
| 35 | 84.273 | 6.483 | 2.001 / 29.12 | element 19 |
| 36 | -52.568 | 6.934 | air |  |
| 37 | -38.8 | 1.8 | 2.001 / 29.12 | element 20 |
| 38 | -91.801 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54 | mm | 0.216 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54 | mm | 0.216 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54 | mm | 0.216 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
