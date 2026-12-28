# Zoom lens, 10 elements, 4.92 to 21.13 mm, f/2.07 to 4.5

- lens: US12265206B2/example-3
- source: US12265206B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.92 to 21.13
- f_number: 2.07 to 4.5
- half_field_deg: 44.4 to 8.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
10 elements and 3 aspheric surfaces. The focal length is 4.92 to 21.13 mm at f/2.07 to 4.5, with a
half field of 44.4 to 8.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d19 |
|---|---|---|---|---|---|
| 1 | 4.92 | 2.07 | 44.4 | 13.78 | 0.77 |
| 2 | 13.03 | 3.29 | 14.2 | 2.89 | 7.5 |
| 3 | 21.13 | 4.5 | 8.69 | 0.35 | 14.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.927 | 0.6 | 2.0509 / 26.9 | element 1 |
| 2 | 11.639 | 1.33 | 1.6935 / 53.2 | element 2 |
| 3 | 16.486 | 3.02 | air | asphere |
| 4 | -10.843 | 0.45 | 1.497 / 81.5 | element 3 |
| 5 | 12.934 | 1.44 | 1.95906 / 17.5 | element 4 |
| 6 | 49.257 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 9.347 | 1.7 | 1.58313 / 59.4 | element 5, asphere |
| 9 | 23.866 | 0.15 | air | asphere |
| 10 | 8.315 | 3.74 | 1.497 / 81.5 | element 6 |
| 11 | -8.261 | 0.36 | air |  |
| 12 | -21.277 | 0.45 | 1.95906 / 17.5 | element 7 |
| 13 | 119.493 | 2.01 | air |  |
| 14 | 16.345 | 2.62 | 1.8 / 29.8 | element 8 |
| 15 | -48.763 | 0.91 | air |  |
| 16 | -5.188 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | -10.584 | 0.4 | air |  |
| 18 | 17.591 | 1.32 | 1.95906 / 17.5 | element 10 |
| 19 | 19.063 | d19 | air |  |
| 20 | infinity | 0.5 | 1.52 / 61.4 |  |
| 21 | infinity | 2.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.44424E-04 | 1.67835E-06 | -3.23823E-08 | 2.05884E-09 |
| 8 | 0 | -4.09901E-04 | -1.49287E-05 | -1.67695E-06 | 8.48762E-09 |
| 9 | 0 | 7.93148E-05 | 2.4494E-06 | -2.77573E-06 | 8.95995E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.92 | mm | 0.0197 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.4 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.03 | mm | 0.0521 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.13 | mm | 0.0845 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
