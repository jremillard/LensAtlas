# Zoom lens, 17 elements, 7.35 to 74.5 mm, f/3.61 to 5.52

- lens: US8498051B2/example-2
- source: US8498051B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.35 to 74.5
- f_number: 3.61 to 5.52
- half_field_deg: 39.3 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for forming an image". It has 17 elements and 3 aspheric surfaces. The focal length is 7.35 to 74.5
mm at f/3.61 to 5.52, with a half field of 39.3 to 4.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d30 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.35 | 3.61 | 39.3 | 1.2034 | 11.9674 | 3.6796 | 1.0307 | 1.829904 |
| 2 | 26.7 | 4.81 | 11.9 | 18.4348 | 3.9193 | 1.535 | 17.3639 | 1.830366 |
| 3 | 74.5 | 5.52 | 4.4 | 29.9784 | 0.9997 | 0.9995 | 25.3742 | 1.830866 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.0312 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 31.8482 | 7.5 | 1.49782 / 82.52 | element 2 |
| 3 | -334.7078 | 0.1 | air |  |
| 4 | 29.6663 | 4.3 | 1.603001 / 65.44 | element 3 |
| 5 | 145 | d5 | air |  |
| 6 | 70 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 65 | 1 | 1.816 / 46.62 | element 5 |
| 8 | 6.8112 | 3.5 | air |  |
| 9 | -18.202 | 0.9 | 1.816 / 46.62 | element 6 |
| 10 | 18.202 | 0.1 | air |  |
| 11 | 12.3957 | 3.1 | 1.84666 / 23.78 | element 7 |
| 12 | -14.2739 | 0.4 | air |  |
| 13 | -10.6946 | 0.9 | 1.816 / 46.62 | element 8 |
| 14 | 54.4104 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 13.3744 | 2.1 | 1.603001 / 65.44 | element 9 |
| 17 | -16.9957 | 0.1 | air |  |
| 18 | 18.4782 | 2.2 | 1.49782 / 82.52 | element 10 |
| 19 | -9.1902 | 0.8 | 1.834 / 37.16 | element 11 |
| 20 | -74.5494 | 1.8 | air |  |
| 21 | -22.5435 | 0.9 | 1.773766 / 47.17 | element 12, asphere |
| 22 | 13.0325 | 1.5 | 1.805181 / 25.42 | element 13 |
| 23 | 32.334 | 1 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | 15.033 | 0.9 | 1.755199 / 27.51 | element 14 |
| 26 | 10.3663 | 2.8 | 1.487489 / 70.44 | element 15 |
| 27 | -21.4146 | 7 | air | asphere |
| 28 | 26.3962 | 2.1 | 1.51633 / 64.14 | element 16 |
| 29 | -38.4909 | 0.9 | 1.755199 / 27.51 | element 17 |
| 30 | -141.0271 | d30 | air |  |
| 31 | infinity | 10 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.5 | air |  |
| 33 | infinity | 1.8 | 1.54437 / 70.51 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -5.8424 | 3.9245E-05 | -1.951E-07 | -6.6908E-10 | 8.2471E-12 |
| 21 | 9.1239 | 1.3994E-04 | 2.2451E-06 | 0 | 0 |
| 27 | 3.5818 | 2.0696E-04 | 1.5336E-06 | -2.6032E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.35 | mm | 0.0294 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.83 | mm | 0.00732 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 26.7 | mm | 0.107 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.83 | mm | 0.0134 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 74.5 | mm | 0.298 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.83 | mm | 0.0372 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
