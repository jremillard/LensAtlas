# Zoom lens, 20 elements, 72 to 194 mm, f/2.9

- lens: US11378789B2/example-9
- source: US11378789B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 194
- f_number: 2.9
- half_field_deg: 16.75 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical apparatus,
and method for producing variable power optical system". It has 20 elements with spherical surfaces
only. The focal length is 72 to 194 mm at f/2.9, with a half field of 16.75 to 6.17 degrees. The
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 | d34 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 2.9 | 16.745 | 1 | 52.118 | 10.299 | 1.828 | 3.007 | 55.575865 |
| 2 | 135 | 2.9 | 8.87 | 33.957 | 19.16 | 8.535 | 3.592 | 2.692 | 55.893669 |
| 3 | 194 | 2.9 | 6.17 | 52.118 | 1 | 10.299 | 1.828 | 2.045 | 56.53845 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.85 | 2 | 1.95375 / 32.33 | element 1 |
| 2 | 89.92 | 8.727 | 1.49782 / 82.57 | element 2 |
| 3 | -1558.5 | 0.1 | air |  |
| 4 | 89.949 | 7.821 | 1.48749 / 70.32 | element 3 |
| 5 | 72460.848 | d5 | air |  |
| 6 | 98.702 | 1.8 | 1.8485 / 43.79 | element 4 |
| 7 | 36.872 | 8.296 | air |  |
| 8 | -73.51 | 1.8 | 1.49782 / 82.57 | element 5 |
| 9 | 155.478 | 0.1 | air |  |
| 10 | 59.278 | 6.93 | 1.84666 / 23.8 | element 6 |
| 11 | -120.924 | 4.232 | air |  |
| 12 | -75.16 | 1.8 | 2.001 / 29.12 | element 7 |
| 13 | 343.766 | d13 | air |  |
| 14 | 185.675 | 4.222 | 1.8485 / 43.79 | element 8 |
| 15 | -140.064 | 0.4 | air |  |
| 16 | 55.13 | 3.823 | 1.90265 / 35.72 | element 9 |
| 17 | 125.48 | 3.009 | air |  |
| 18 | infinity | 2.882 | air | stop |
| 19 | -125.43 | 1.8 | 1.6727 / 32.18 | element 10 |
| 20 | 51.413 | 2.056 | air |  |
| 21 | 118.685 | 2.347 | 1.788 / 47.35 | element 11 |
| 22 | 247.284 | d22 | air |  |
| 23 | 53.923 | 7.185 | 1.713 / 53.96 | element 12 |
| 24 | -166.523 | 0.1 | air |  |
| 25 | 38.822 | 1.8 | 1.74077 / 27.74 | element 13 |
| 26 | 20.34 | 7.703 | 1.49782 / 82.57 | element 14 |
| 27 | 194.476 | d27 | air |  |
| 28 | 504.17 | 1.8 | 1.7495 / 35.25 | element 15 |
| 29 | 37.089 | 4.363 | air |  |
| 30 | 246.883 | 1.2 | 1.834 / 37.18 | element 16 |
| 31 | 59.359 | 1.026 | air |  |
| 32 | 246.628 | 1.2 | 1.66755 / 41.87 | element 17 |
| 33 | 25.982 | 3.158 | 1.84666 / 23.8 | element 18 |
| 34 | 52.993 | d34 | air |  |
| 35 | 90.879 | 3.667 | 1.49782 / 82.57 | element 19 |
| 36 | -86.341 | 14.995 | air |  |
| 37 | 80.158 | 3.147 | 1.84666 / 23.8 | element 20 |
| 38 | 359.653 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.6 | mm | 0.222 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.9 | mm | 0.224 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.5 | mm | 0.226 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
