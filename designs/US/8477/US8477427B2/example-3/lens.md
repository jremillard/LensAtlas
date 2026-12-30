# Zoom lens, 8 elements, 10 to 27 mm, f/3.47 to 5.74

- lens: US8477427B2/example-3
- source: US8477427B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 27
- f_number: 3.47 to 5.74
- half_field_deg: 42.4 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped with
zoom lens system and method for zooming zoom lens system". It has 8 elements and one aspheric
surface. The focal length is 10 to 27 mm at f/3.47 to 5.74, with a half field of 42.4 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 10 | 3.47 | 42.4 | 20.78385 | 13.98095 | 2.400407 |
| 2 | 15 | 4.13 | 30.1 | 10.15898 | 19.49597 | 2.400629 |
| 3 | 27 | 5.74 | 17.5 | 0.71465 | 32.73202 | 2.401413 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.1906 | 1 | 1.76802 / 49.2 | element 1 |
| 2 | 8.3114 | 5.678 | air | asphere |
| 3 | 65.2135 | 1 | 1.64 / 60.1 | element 2 |
| 4 | 21.2771 | 2.7043 | air |  |
| 5 | 16.8342 | 2.0978 | 1.84666 / 23.8 | element 3 |
| 6 | 28.4975 | d6 | air |  |
| 7 | 19.3977 | 1.5319 | 1.755 / 52.3 | element 4 |
| 8 | -67.033 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 16.7695 | 2.3518 | 1.603 / 65.4 | element 5 |
| 11 | -14.6803 | 6 | 1.883 / 40.8 | element 6 |
| 12 | 13.0479 | 0.5 | air |  |
| 13 | 32.6939 | 1 | 1.801 / 35 | element 7 |
| 14 | 9.1397 | 3.9018 | 1.6779 / 55.3 | element 8 |
| 15 | -16.5906 | d15 | air |  |
| 16 | infinity | 3.57 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4094 | 1.4085E-05 | 1.0271E-07 | -3.6073E-10 | 5.9656E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
