# Zoom lens, 10 elements, 18 to 55.998 mm, f/3.55 to 4.55

- lens: US9164259B2/example-4
- source: US9164259B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18 to 55.998
- f_number: 3.55 to 4.55
- half_field_deg: 38.27 to 14.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zooming optical system, imaging optical device,
and digital device". It has 10 elements and 4 aspheric surfaces. The focal length is 18 to 55.998 mm
at f/3.55 to 4.55, with a half field of 38.27 to 14.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18 | 3.55 | 38.27 | 0.5 | 15.182 | 3.217 | 8.094 | 12 | 1.000327 |
| 2 | 31.75 | 4 | 24.097 | 9.118 | 6.694 | 4.878 | 6.434 | 20.404 | 1.000204 |
| 3 | 55.998 | 4.55 | 14.229 | 22.2 | 1.933 | 8.737 | 2.575 | 28.549 | 0.997012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.791 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 27.463 | 6.97 | 1.8042 / 46.49 | element 2 |
| 3 | 116.494 | d3 | air |  |
| 4 | 50.736 | 1.2 | 1.83481 / 42.72 | element 3 |
| 5 | 10.693 | 8.256 | air |  |
| 6 | -40.325 | 0.8 | 1.48749 / 70.45 | element 4 |
| 7 | 14.459 | 4.306 | 1.90366 / 31.31 | element 5 |
| 8 | 48.408 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 11.911 | 3.827 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -54.577 | 1.766 | air | asphere |
| 12 | -214.156 | 3.562 | 1.834 / 37.35 | element 7 |
| 13 | 9.23 | 3.897 | 1.497 / 81.61 | element 8 |
| 14 | -19.179 | d14 | air |  |
| 15 | 78.621 | 1.224 | 1.83441 / 37.28 | element 9, asphere |
| 16 | -1935.117 | d16 | air | asphere |
| 17 | -21.758 | 1 | 1.497 / 81.61 | element 10 |
| 18 | -43.189 | d18 | air |  |
| 19 | infinity | 3 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.99911E-05 | -7.41608E-07 | 1.28111E-08 |
| 11 | 0 | 5.3765E-05 | -6.96376E-07 | 1.63874E-08 |
| 15 | 0 | -8.91337E-05 | -1.25301E-06 | -1.27467E-08 |
| 16 | 0 | -8.99199E-05 | -1.40522E-06 | -8.90861E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18 | mm | 0.072 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.27 deg, position 1 | 12.886 | mm | 0.258 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 31.75 | mm | 0.127 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 55.998 | mm | 0.224 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.998 | mm | 0.028 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
