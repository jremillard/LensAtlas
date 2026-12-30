# Zoom lens, 14 elements, 14 to 18 mm, f/4.06 to 4.68

- lens: US7589905B2/example-3
- source: US7589905B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 18
- f_number: 4.06 to 4.68
- half_field_deg: 57.8 to 49.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 14 to 18 mm at
f/4.06 to 4.68, with a half field of 57.8 to 49.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 14 | 4.06 | 57.8 | 11.37 | 14.84 | 2.05 | 40.315953 |
| 2 | 16 | 4.41 | 53.4 | 8.07 | 13.1 | 6.83 | 40.574942 |
| 3 | 18 | 4.68 | 49.6 | 5.16 | 10.79 | 9.4 | 43.224843 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.1129 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 25.1416 | 7.22 | air |  |
| 3 | 44.0146 | 3.5 | 1.58312 / 59.4 | element 2 |
| 4 | 15.2219 | 8.67 | air | asphere |
| 5 | 76.4343 | 7 | 1.65411 / 39.7 | element 3 |
| 6 | -41.5098 | 1.8 | 1.60311 / 60.6 | element 4 |
| 7 | 20.614 | d7 | air |  |
| 8 | -126.8003 | 3.09 | 1.72825 / 28.5 | element 5 |
| 9 | -27.6428 | 1.57 | air |  |
| 10 | -19.4369 | 1.2 | 1.60311 / 60.6 | element 6 |
| 11 | -68.1078 | 0.2 | air |  |
| 12 | 59.8159 | 4.14 | 1.51742 / 52.4 | element 7 |
| 13 | -25.5672 | d13 | air |  |
| 14 | infinity | 3.98 | air | stop |
| 15 | -60.8323 | 1 | 1.8348 / 42.7 | element 8 |
| 16 | 32.9555 | 0.2 | air |  |
| 17 | 20.4308 | 2.6 | 1.5927 / 35.3 | element 9 |
| 18 | -88.3811 | 0.2 | air |  |
| 19 | 24.3987 | 1 | 1.834 / 37.2 | element 10 |
| 20 | 12.2001 | 6.19 | 1.497 / 81.5 | element 11 |
| 21 | -28.7101 | d21 | air |  |
| 22 | -16.6417 | 1.2 | 1.834 / 37.2 | element 12 |
| 23 | 345.6984 | 0.15 | air |  |
| 24 | 49.8097 | 8.19 | 1.497 / 81.5 | element 13 |
| 25 | -19.4123 | 0.15 | air |  |
| 26 | -123.5357 | 5 | 1.58312 / 59.4 | element 14 |
| 27 | -29.2968 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.690968 | -9.9343E-06 | 1.21449E-08 | -9.045E-12 | -1.22831E-13 |
| 27 | 0 | 1.94047E-05 | 1.10687E-08 | 8.70154E-11 | 1.0639E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.32 | mm | 0.161 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 57.8 deg, position 1 | 21.64 | mm | 0.433 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.57 | mm | 0.162 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.22 | mm | 0.173 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
