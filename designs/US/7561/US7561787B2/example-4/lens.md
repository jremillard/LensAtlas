# Zoom lens, 18 elements, 18.78 to 77.96 mm, f/2.75 to 4.75

- lens: US7561787B2/example-4
- source: US7561787B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.78 to 77.96
- f_number: 2.75 to 4.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Reduction optical system with a
meniscus single-lens element". It has 18 elements and 4 aspheric surfaces. The focal length is 18.78
to 77.96 mm at f/2.75 to 4.75. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d21 | d25 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.78 | 2.75 | not given | 1.719 | 12.303 | 5.535 | 1.503 | 2.601308 |
| 2 | 38.01 | 3.31 | not given | 14.295 | 5.896 | 2.242 | 15.272 | 2.601368 |
| 3 | 77.96 | 4.75 | not given | 22.456 | 0.8 | 0.9 | 38.417 | 2.60177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.528 | 2 | 1.8335 / 21 | element 1 |
| 2 | 84.301 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 84.301 | 5.8 | 1.618 / 63.39 | element 3 |
| 4 | -730.183 | 0.1 | air |  |
| 5 | 36.621 | 5.3 | 1.6968 / 56.47 | element 4 |
| 6 | 107.289 | d6 | air |  |
| 7 | 64.416 | 0.95 | 1.85 / 40.04 | element 5, asphere |
| 8 | 13.085 | 5.115 | air |  |
| 9 | -28.691 | 0.95 | 1.7725 / 49.77 | element 6 |
| 10 | 40.006 | 0.1 | air |  |
| 11 | 25.888 | 3.526 | 1.75 / 25.14 | element 7 |
| 12 | -25.764 | 1.291 | air |  |
| 13 | -15.956 | 0.95 | 1.7545 / 51.57 | element 8 |
| 14 | -54.247 | d14 | air |  |
| 15 | infinity | 0.9 | air | stop |
| 16 | 23.71 | 3.752 | 1.51823 / 58.96 | element 9 |
| 17 | -27.162 | 0.1 | air |  |
| 18 | 32.684 | 2.258 | 1.51823 / 58.96 | element 10 |
| 19 | -78.545 | 1.8 | air |  |
| 20 | -19.487 | 0.95 | 1.7552 / 27.51 | element 11 |
| 21 | 2373.831 | d21 | air |  |
| 22 | 26.771 | 5.3 | 1.5168 / 64.2 | element 12 |
| 23 | -21.298 | 0.741 | air |  |
| 24 | 49.483 | 1.906 | 1.7745 / 44.46 | element 13, asphere |
| 25 | 19.178 | d25 | air | asphere |
| 26 | 25.497 | 3.122 | 1.84666 / 23.78 | element 14 |
| 27 | 31.844 | 1.483 | air |  |
| 28 | 35.222 | 5.517 | 1.80518 / 25.46 | element 15 |
| 29 | 15.593 | 0.01 | 1.514 / 42.83 | element 16 |
| 30 | 15.593 | 3.626 | 1.48749 / 70.44 | element 17 |
| 31 | 21.284 | 1.955 | air |  |
| 32 | 30.888 | 9.939 | 1.48749 / 70.44 | element 18 |
| 33 | 106.732 | 1.651 | air | asphere |
| 34 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 9.997391E-06 | -9.4151286E-08 | 1.5226578E-09 | -8.8522992E-12 | 2.4101655E-14 |
| 24 | 0 | -6.6535205E-05 | -3.0028464E-07 | -3.8681142E-10 | -1.7886777E-11 | 1.0706239E-13 |
| 25 | 0 | -1.9933886E-05 | -7.5128003E-08 | -2.6300084E-09 | 5.9431474E-12 | 4.5458882E-14 |
| 33 | 0 | -4.4927397E-06 | -5.8238101E-08 | 2.1826259E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.78 | mm | 0.0751 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 38.01 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 77.96 | mm | 0.312 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
