# Zoom lens, 14 elements, 16.48 to 29.1 mm, f/4.42 to 5.87

- lens: US8830592B2/example-3
- source: US8830592B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 29.1
- f_number: 4.42 to 5.87
- half_field_deg: 53.2 to 35.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus, and method for
manufacturing zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 16.48 to
29.1 mm at f/4.42 to 5.87, with a half field of 53.2 to 35.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d24 |
|---|---|---|---|---|---|
| 1 | 16.48 | 4.42 | 53.2 | 22.83872 | 38.291599 |
| 2 | 24 | 5.28 | 41.29 | 7.47624 | 50.877955 |
| 3 | 29.1 | 5.87 | 35.96 | 1.57589 | 59.413918 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.7358 | 3 | 1.744429 / 49.52 | element 1, asphere |
| 2 | 14.1379 | 9 | air | asphere |
| 3 | 75.579 | 3 | 1.5168 / 64.12 | element 2 |
| 4 | 40 | 0.5 | 1.55389 / 38.09 | element 3 |
| 5 | 83.8029 | 6 | air | asphere |
| 6 | -77.5324 | 2 | 1.816 / 46.63 | element 4 |
| 7 | 17.4612 | 6.5 | 1.60342 / 38.02 | element 5 |
| 8 | 70.9358 | 1.05 | air |  |
| 9 | 34.6649 | 5 | 1.71736 / 29.52 | element 6 |
| 10 | -214.0325 | d10 | air |  |
| 11 | 27.4177 | 1 | 1.788 / 47.38 | element 7 |
| 12 | 15.1887 | 3 | 1.49782 / 82.56 | element 8 |
| 13 | -218.1559 | 6.00001 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | 23.2434 | 2.8 | 1.48749 / 70.45 | element 9 |
| 16 | -45.2239 | 4.627 | air |  |
| 17 | -39.0084 | 8 | 1.755 / 52.29 | element 10 |
| 18 | 114.1192 | 2 | air |  |
| 19 | -94.3568 | 1 | 1.755 / 52.29 | element 11 |
| 20 | 26.8051 | 5 | 1.51823 / 58.89 | element 12 |
| 21 | -18.1493 | 0.1 | air |  |
| 22 | 471.7364 | 5.5 | 1.49782 / 82.56 | element 13 |
| 23 | -12.7396 | 1 | 1.83481 / 42.72 | element 14 |
| 24 | -33.4851 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3.0103 | 1.16908E-06 | 4.58987E-10 | 4.52741E-14 | -7.38248E-16 | 0 |
| 2 | -1.0638 | -7.94597E-07 | -5.98169E-09 | 2.11786E-11 | -5.51429E-14 | 8.1892E-17 |
| 5 | -6.6064 | 2.51241E-05 | 2.20702E-08 | 5.50134E-11 | -1.42359E-13 | -7.201E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.29 | mm | 0.153 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 53.2 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.88 | mm | 0.204 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.41 | mm | 0.238 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
