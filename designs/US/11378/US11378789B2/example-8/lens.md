# Zoom lens, 20 elements, 72 to 194 mm, f/2.9

- lens: US11378789B2/example-8
- source: US11378789B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 194
- f_number: 2.9
- half_field_deg: 16.79 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus,
and method for producing variable power optical system". It has 20 elements with spherical surfaces
only. The focal length is 72 to 194 mm at f/2.9, with a half field of 16.79 to 6.17 degrees. The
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d38 |
|---|---|---|---|---|---|---|---|
| 1 | 72 | 2.9 | 16.79 | 1 | 49.267 | 13.75 | 54.434058 |
| 2 | 135 | 2.9 | 8.845 | 33.87 | 23.339 | 6.808 | 54.434335 |
| 3 | 194 | 2.9 | 6.17 | 43.739 | 1 | 19.278 | 54.434957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.573 | 2 | 2.001 / 29.12 | element 1 |
| 2 | 91.948 | 8.573 | 1.49782 / 82.57 | element 2 |
| 3 | -1585.732 | 0.1 | air |  |
| 4 | 84.937 | 7.813 | 1.59319 / 67.9 | element 3 |
| 5 | 1191.702 | d5 | air |  |
| 6 | 108.791 | 1.8 | 1.788 / 47.35 | element 4 |
| 7 | 36.574 | 8.038 | air |  |
| 8 | -80.559 | 1.8 | 1.49782 / 82.57 | element 5 |
| 9 | 130.715 | 0.1 | air |  |
| 10 | 58.23 | 6.323 | 1.84666 / 23.8 | element 6 |
| 11 | -208.863 | 7.694 | air |  |
| 12 | -75.425 | 1.8 | 1.95375 / 32.33 | element 7 |
| 13 | 360.429 | d13 | air |  |
| 14 | 169.455 | 3.226 | 1.83481 / 42.73 | element 8 |
| 15 | -438.491 | 0.4 | air |  |
| 16 | 45.961 | 4.937 | 1.59319 / 67.9 | element 9 |
| 17 | 157.123 | 7.817 | air |  |
| 18 | infinity | 1.565 | air | stop |
| 19 | -2437.915 | 1.8 | 1.71736 / 29.57 | element 10 |
| 20 | 45.9 | 2.328 | air |  |
| 21 | 122.231 | 3.21 | 1.83481 / 42.73 | element 11 |
| 22 | -457.596 | d22 | air |  |
| 23 | 40.38 | 4.365 | 1.83481 / 42.73 | element 12 |
| 24 | 156.474 | 0.1 | air |  |
| 25 | 37.439 | 1.8 | 1.85026 / 32.35 | element 13 |
| 26 | 19.61 | 6.721 | 1.49782 / 82.57 | element 14 |
| 27 | 165.358 | 2.209 | air |  |
| 28 | 10194.939 | 1.8 | 1.83481 / 42.73 | element 15 |
| 29 | 50.974 | 3.997 | air |  |
| 30 | -2289.058 | 1.2 | 1.68893 / 31.16 | element 16 |
| 31 | 21.117 | 3.779 | 1.84666 / 23.8 | element 17 |
| 32 | 62.561 | 1.098 | air |  |
| 33 | 181.371 | 1.2 | 1.58267 / 46.48 | element 18 |
| 34 | 41.402 | 4.979 | air |  |
| 35 | 96.615 | 4.225 | 1.49782 / 82.57 | element 19 |
| 36 | -61.209 | 8.922 | air |  |
| 37 | 66.412 | 2.594 | 1.84666 / 23.8 | element 20 |
| 38 | 122.57 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.2 | mm | 0.221 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.2 | mm | 0.221 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.2 | mm | 0.221 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 54.4341),
  `bf_2` (calculated 54.4343), `bf_3` (calculated 54.435). The patent means something else, or the
  number was misread.
