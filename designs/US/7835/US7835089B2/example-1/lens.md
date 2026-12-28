# Zoom lens, 12 elements, 5.152 to 24.237 mm, f/4.08 to 6.01

- lens: US7835089B2/example-1
- source: US7835089B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.152 to 24.237
- f_number: 4.08 to 6.01
- half_field_deg: 40.17 to 9.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus having the same, and
manufacturing method". It has 12 elements and 5 aspheric surfaces. The focal length is 5.152 to
24.237 mm at f/4.08 to 6.01, with a half field of 40.17 to 9.39 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15198 | 4.07957 | 40.1743 | 0.5 | 8.95013 | 8.46078 | 1 | 6.37908 | 0.599821 |
| 2 | 10.14958 | 4.49619 | 21.63392 | 5.12487 | 4.32527 | 5.49176 | 2.03367 | 8.31442 | 0.599237 |
| 3 | 24.23663 | 6.0103 | 9.39484 | 8.85015 | 0.59999 | 1 | 1.80337 | 13.03648 | 0.597851 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.7315 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 9.0107 | 2.68 | air |  |
| 3 | infinity | 8.4 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.449 | 2.55 | 1.6935 / 53.22 | element 2, asphere |
| 6 | -16.9884 | d6 | air | asphere |
| 7 | -33.2204 | 0.7 | 1.76546 / 46.73 | element 3 |
| 8 | 6.2472 | 1 | air | asphere |
| 9 | -15.7537 | 0.5 | 1.882997 / 40.76 | element 4 |
| 10 | 8.3323 | 1.8 | 1.92286 / 20.88 | element 5 |
| 11 | -36.3999 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 8.0796 | 1.3 | 1.6935 / 53.22 | element 6 |
| 14 | -36.4376 | 0.1 | air | asphere |
| 15 | 6.9367 | 1.55 | 1.518229 / 58.93 | element 7 |
| 16 | -11.636 | 0.4 | 1.882997 / 40.76 | element 8 |
| 17 | 7.2546 | d17 | air |  |
| 18 | 14.5309 | 3.45 | 1.6935 / 53.22 | element 9, asphere |
| 19 | -5.5042 | 0.65 | 1.903658 / 31.31 | element 10 |
| 20 | -10.6985 | d20 | air |  |
| 21 | 17.0925 | 2.6 | 1.603001 / 65.44 | element 11 |
| 22 | -7.5018 | 0.5 | 1.834 / 37.16 | element 12 |
| 23 | 16.56 | d23 | air |  |
| 24 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -8.0874E-05 | -1.6496E-07 | -3.1535E-09 |
| 6 | 0 | 3.5491E-05 | 8.3904E-08 | -3.9533E-09 |
| 8 | 0 | -4.9415E-04 | -2.3768E-06 | -2.0385E-07 |
| 14 | 0 | 6.5273E-05 | -9.4028E-07 | 0 |
| 18 | -0.9008 | -1.0921E-04 | 3.9691E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15198 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5996 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.1743 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.14958 | mm | 0.0406 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59893 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.23663 | mm | 0.0969 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59717 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
