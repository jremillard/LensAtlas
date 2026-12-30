# Zoom lens, 19 elements, 82 to 390 mm, f/5.05 to 5.82

- lens: US10459207B2/example-4
- source: US10459207B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 390
- f_number: 5.05 to 5.82
- half_field_deg: 14.85 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus, and
manufacturing method for the zooming optical system". It has 19 elements with spherical surfaces
only. The focal length is 82 to 390 mm at f/5.05 to 5.82, with a half field of 14.85 to 3.1 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82 | 5.05 | 14.85 | 2.299 | 24.152 | 7.126 | 17.672 | 32.546 | 67.521303 |
| 2 | 200 | 5.61 | 6 | 44.305 | 13.739 | 17.538 | 6.713 | 31.055 | 79.976026 |
| 3 | 390 | 5.82 | 3.1 | 64.299 | 2 | 29.278 | 2.399 | 23.798 | 91.542578 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.795 | 2 | 1.883 / 40.7 | element 1 |
| 2 | 84.747 | 10.413 | 1.49782 / 82.6 | element 2 |
| 3 | -538.594 | 0.1 | air |  |
| 4 | 82.998 | 9.958 | 1.49782 / 82.6 | element 3 |
| 5 | -1048.042 | d5 | air |  |
| 6 | 170.969 | 6.158 | 1.801 / 34.9 | element 4 |
| 7 | -66.891 | 2 | 1.603 / 65.4 | element 5 |
| 8 | 82.527 | 5.163 | air |  |
| 9 | -168.234 | 2 | 1.788 / 47.4 | element 6 |
| 10 | 41.763 | 3.001 | 1.84666 / 23.8 | element 7 |
| 11 | 88.369 | 6.493 | air |  |
| 12 | -43.051 | 1.8 | 1.816 / 46.6 | element 8 |
| 13 | 411.913 | d13 | air |  |
| 14 | 137.043 | 4.617 | 1.618 / 63.3 | element 9 |
| 15 | -72.111 | 0.1 | air |  |
| 16 | 62.009 | 2 | 1.90366 / 31.3 | element 10 |
| 17 | 34.15 | 6.473 | 1.618 / 63.3 | element 11 |
| 18 | -167.969 | d18 | air |  |
| 19 | -50.276 | 1.5 | 1.71999 / 50.3 | element 12 |
| 20 | 34.293 | 4 | 1.79504 / 28.7 | element 13 |
| 21 | 221.433 | d21 | air |  |
| 22 | infinity | 2 | air | stop |
| 23 | 178.755 | 2 | 1.84666 / 23.8 | element 14 |
| 24 | 75.314 | 5.063 | 1.5168 / 63.9 | element 15 |
| 25 | -50.146 | 0.107 | air |  |
| 26 | 72.928 | 4.62 | 1.51823 / 58.8 | element 16 |
| 27 | -62.568 | 2 | 1.84666 / 23.8 | element 17 |
| 28 | -197.918 | d28 | air |  |
| 29 | 42.99 | 4.937 | 1.71736 / 29.6 | element 18 |
| 30 | -55.338 | 1.5 | 1.83481 / 42.7 | element 19 |
| 31 | 37.334 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58.1 | mm | 0.232 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 70.5 | mm | 0.282 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.1 | mm | 0.328 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 67.5213),
  `bf_2` (calculated 79.976), `bf_3` (calculated 91.5426). The patent means something else, or the
  number was misread.
