# Zoom lens, 11 elements, 4.64 to 61.17 mm, f/3.44 to 6.13

- lens: US8995064B2/example-3
- source: US8995064B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 61.17
- f_number: 3.44 to 6.13
- half_field_deg: 42.16 to 3.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus, and method for
manufacturing zoom lens". It has 11 elements and 2 aspheric surfaces. The focal length is 4.64 to
61.17 mm at f/3.44 to 6.13, with a half field of 42.16 to 3.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.64 | 3.44 | 42.16 | 0.9 | 12.4583 | 5.1924 | 3.8891 | 0.550128 |
| 2 | 26.42 | 5.09 | 8.69 | 15.933 | 1.7867 | 5.5906 | 12.4912 | 0.546043 |
| 3 | 61.17 | 6.13 | 3.71 | 22.0994 | 0.4999 | 19.6169 | 2.2935 | 0.532404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.3271 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 31.24 | 2.65 | 1.49782 / 82.57 | element 2 |
| 3 | -178.5385 | 0.1 | air |  |
| 4 | 22.5055 | 2.05 | 1.72916 / 54.61 | element 3 |
| 5 | 62.7756 | d5 | air |  |
| 6 | -313.8859 | 0.7 | 1.883 / 40.66 | element 4 |
| 7 | 5.3812 | 2.1 | air |  |
| 8 | -35.2565 | 0.6 | 1.883 / 40.66 | element 5 |
| 9 | 11.7404 | 0.4 | air |  |
| 10 | 9.568 | 1.4 | 1.94595 / 17.98 | element 6 |
| 11 | 61.9775 | d11 | air |  |
| 12 | infinity | 0.7 | air | stop |
| 13 | 4.9052 | 1.5 | 1.77377 / 47.25 | element 7, asphere |
| 14 | 79.3207 | 0.8 | air |  |
| 15 | 10.9134 | 0.5 | 2.00069 / 25.46 | element 8 |
| 16 | 4.0389 | 0.35 | air |  |
| 17 | 7.9088 | 1.5 | 1.49782 / 82.57 | element 9 |
| 18 | -27.7252 | d18 | air |  |
| 19 | 17.9009 | 1.8 | 1.77377 / 47.25 | element 10, asphere |
| 20 | -37.8473 | 0.2 | air |  |
| 21 | -23.5026 | 0.6 | 1.84666 / 23.8 | element 11 |
| 22 | -191.9692 | d22 | air |  |
| 23 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.31 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.4336 | -1.72762E-04 | -4.46945E-06 | 0 | 0 |
| 19 | 0 | 4.70223E-05 | 5.7466E-07 | 2.14665E-09 | 8.73283E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.55 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.16 deg, position 1 | 3.5 | mm | 0.07 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 26.42 | mm | 0.106 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.546 | mm | 0.0132 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 61.17 | mm | 0.245 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.532 | mm | 0.0306 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
