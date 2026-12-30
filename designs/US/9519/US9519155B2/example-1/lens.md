# Zoom lens, 18 elements, 95 to 226.6 mm, f/4.68 to 4.7

- lens: US9519155B2/example-1
- source: US9519155B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 95 to 226.6
- f_number: 4.68 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus and method for
manufacturing the optical system". It has 18 elements with spherical surfaces only. The focal length
is 95 to 226.6 mm at f/4.68 to 4.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 95 | 4.68 | not given | 1.6 | 61.4 | 11.8 | 50.782821 |
| 2 | 163.1 | not given | not given | 46.7 | 2.5 | 25.7 | 50.715973 |
| 3 | 226.6 | 4.7 | not given | 68.9 | 3.4 | 2.7 | 50.607132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.56 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 101.277 | 7 | 1.49782 / 82.51 | element 2 |
| 3 | 546.812 | 1 | air |  |
| 4 | 77.194 | 4 | 1.49782 / 82.51 | element 3 |
| 5 | 124.044 | d5 | air |  |
| 6 | 40.981 | 5 | 1.78472 / 25.68 | element 4 |
| 7 | 59.996 | 1.5 | 1.883 / 40.77 | element 5 |
| 8 | 36.961 | 6.7 | air |  |
| 9 | -131.117 | 3.4 | 1.80518 / 25.43 | element 6 |
| 10 | -53.784 | 1.5 | 1.883 / 40.77 | element 7 |
| 11 | 197.416 | d11 | air |  |
| 12 | -172.226 | 3 | 1.7552 / 27.51 | element 8 |
| 13 | -80 | 2 | 1.72 / 43.69 | element 9 |
| 14 | -364.448 | d14 | air |  |
| 15 | infinity | 3 | air | stop |
| 16 | -636.174 | 4 | 1.49782 / 82.51 | element 10 |
| 17 | -57.515 | 0.3 | air |  |
| 18 | 84.998 | 6 | 1.48749 / 70.45 | element 11 |
| 19 | -47.705 | 2 | 1.7495 / 35.04 | element 12 |
| 20 | -289.998 | 25.9 | air |  |
| 21 | 70.499 | 4.6 | 1.49782 / 82.56 | element 13 |
| 22 | -117.909 | 25.9 | air |  |
| 23 | -188.78 | 3.5 | 1.72825 / 28.46 | element 14 |
| 24 | -111.267 | 1.5 | 1.788 / 47.38 | element 15 |
| 25 | 46.602 | 5 | air |  |
| 26 | -119.084 | 2 | 1.51823 / 58.89 | element 16 |
| 27 | -220 | 5 | air |  |
| 28 | -30.419 | 3 | 1.5168 / 64.12 | element 17 |
| 29 | -48.713 | 0.2 | air |  |
| 30 | 228.879 | 5 | 1.744 / 44.79 | element 18 |
| 31 | -64.531 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 95 | mm | 0.38 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.6 | mm | 0.202 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 163.1 | mm | 0.652 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.6 | mm | 0.202 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 226.6 | mm | 0.906 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.6 | mm | 0.202 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
