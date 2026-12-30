# Zoom lens, 19 elements, 24.616 to 194.013 mm, f/4.12 to 6.5

- lens: US12313826B2/example-7
- source: US12313826B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.616 to 194.013
- f_number: 4.12 to 6.5
- half_field_deg: 43.27 to 6.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 19 elements and 3 aspheric surfaces. The focal length
is 24.616 to 194.013 mm at f/4.12 to 6.5, with a half field of 43.27 to 6.09 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 | d28 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.616 | 4.12 | 43.2685 | 1.562 | 19.428 | 13.086 | 4.931 | 9.947 | 11.755488 |
| 2 | 105 | 6.306 | 11.0505 | 40.013 | 4.423 | 3.754 | 5.545 | 18.665 | 31.169797 |
| 3 | 194.013 | 6.504 | 6.088 | 56.454 | 1.154 | 1.522 | 1.907 | 24.534 | 39.035683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.3738 | 1.7 | 1.90366 / 31.27 | element 1 |
| 2 | 78.6477 | 0.867 | air |  |
| 3 | 81.6837 | 6.232 | 1.59319 / 67.9 | element 2 |
| 4 | -439.3499 | 0.1 | air |  |
| 5 | 64.3082 | 5.536 | 1.59319 / 67.9 | element 3 |
| 6 | 450.3005 | d6 | air |  |
| 7 | 223.6808 | 1.1 | 1.90265 / 35.72 | element 4 |
| 8 | 19.0643 | 5.167 | air |  |
| 9 | -52.463 | 1 | 1.68348 / 54.8 | element 5 |
| 10 | 49.3763 | 0.579 | air |  |
| 11 | 34.8596 | 3.123 | 1.92286 / 20.88 | element 6 |
| 12 | -79.4803 | 0.778 | air |  |
| 13 | -33.9609 | 0.902 | 1.816 / 46.59 | element 7 |
| 14 | -2925.8296 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 42.7215 | 2.329 | 1.90265 / 35.72 | element 8 |
| 17 | -223.0185 | 0.5 | air |  |
| 18 | 36.5396 | 1 | 2.001 / 29.12 | element 9 |
| 19 | 20.7582 | 3.544 | 1.57957 / 53.74 | element 10 |
| 20 | -71.5423 | 1.387 | air |  |
| 21 | -37.2902 | 1.001 | 1.95375 / 32.33 | element 11 |
| 22 | -437.7011 | d22 | air |  |
| 23 | 37.7178 | 4.779 | 1.83481 / 42.73 | element 12 |
| 24 | -37.7178 | 1 | 1.90366 / 31.27 | element 13 |
| 25 | -338.6189 | 0.1 | air |  |
| 26 | 31.18 | 3.102 | 1.95375 / 32.33 | element 14 |
| 27 | 15.3467 | 8.806 | 1.4971 / 81.49 | element 15 |
| 28 | -42.8635 | d28 | air | asphere |
| 29 | 490.7749 | 3.221 | 1.84666 / 23.8 | element 16 |
| 30 | -34.2166 | 1.001 | 1.85135 / 40.13 | element 17 |
| 31 | 31.3962 | d31 | air | asphere |
| 32 | -18.5849 | 1.4 | 1.85135 / 40.13 | element 18 |
| 33 | -25.9396 | 0.1 | air | asphere |
| 34 | 179.9029 | 3.8234 | 1.68376 / 37.57 | element 19 |
| 35 | -92.9069 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 28 | 0 | 2.86E-05 | -1.68E-07 | 2.77E-09 | -2.49E-11 | 7.74E-14 |
| 31 | 0 | -7.57279E-06 | 1.58867E-07 | -2.59261E-09 | 2.08033E-11 | -5.7658E-14 |
| 33 | 0 | -7.21237E-07 | -1.27431E-08 | 8.85331E-11 | -2.09373E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.616 | mm | 0.0985 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.756 | mm | 0.047 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.2685 deg, position 1 | 21.039 | mm | 0.421 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.173 | mm | 0.125 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 194.013 | mm | 0.776 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.042 | mm | 0.156 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
