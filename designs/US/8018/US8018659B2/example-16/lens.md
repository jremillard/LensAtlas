# Zoom lens, 11 elements, 6.049 to 29.955 mm, f/3.95 to 4.67

- lens: US8018659B2/example-16
- source: US8018659B2
- example: Numerical Example 16, TABLE-US-00062 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.049 to 29.955
- f_number: 3.95 to 4.67
- half_field_deg: 36.8 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 11 elements and 6 aspheric surfaces. The focal
length is 6.049 to 29.955 mm at f/3.95 to 4.67, with a half field of 36.8 to 7.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.04854 | 3.95 | 36.8 | 0.60676 | 9.63307 | 5.10636 | 4.37904 |
| 2 | 13.53462 | 4.252 | 16.1 | 5.42276 | 4.7911 | 3.0357 | 6.4601 |
| 3 | 29.95479 | 4.6745 | 7.2 | 8.8387 | 1.40123 | 1.28066 | 8.20476 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3279 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 14.5172 | 1.8 | air |  |
| 3 | infinity | 9.5 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 11.2902 | 3.1 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -40.1582 | 0.1 | 1.63494 / 23.22 | element 3, asphere |
| 7 | -55.992 | d7 | air |  |
| 8 | -53.2497 | 0.5 | 1.83481 / 42.71 | element 4 |
| 9 | 6.4066 | 1 | air |  |
| 10 | -8.969 | 0.5 | 1.8061 / 40.92 | element 5 |
| 11 | 5.7354 | 1.4 | 1.8081 / 22.76 | element 6 |
| 12 | -89.8331 | d12 | air |  |
| 13 | infinity | 0.8 | air | stop |
| 14 | 9.6873 | 1.5 | 1.51633 / 64.14 | element 7, asphere |
| 15 | -40.268 | d15 | air |  |
| 16 | 22.9449 | 1.8 | 1.7432 / 49.34 | element 8, asphere |
| 17 | -8.4669 | 0.5 | 1.8081 / 22.76 | element 9 |
| 18 | -12.398 | d18 | air |  |
| 19 | -11.2318 | 0.6 | 2.14352 / 17.77 | element 10, asphere |
| 20 | 89.5111 | 5.7315 | air |  |
| 21 | 5.398 | 2.2 | 1.48749 / 70.23 | element 11, asphere |
| 22 | 8.267 | 2.45578 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.7994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.0562 | -1.0635E-04 | -3.3073E-07 | -3.5038E-09 |
| 6 | 0.6015 | -3.1085E-04 | 3.6175E-06 | -1.5913E-08 |
| 14 | 0.0653 | -2.9532E-04 | -3.6675E-06 | 2.7757E-07 |
| 16 | -0.0724 | -3.3421E-04 | 5.5697E-06 | -4.4877E-07 |
| 19 | 0.0658 | 5.3557E-04 | -1.9173E-05 | 1.338E-06 |
| 21 | -0.0668 | -7.2957E-04 | -1.1862E-05 | -1.0182E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.04854 | mm | 0.0242 | printed | TABLE-US-00062 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79942 | mm | 0.006 | printed | TABLE-US-00062 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.8 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00062 or the text next to it |
| f_2 | focal length | position 2 | 13.53462 | mm | 0.0541 | printed | TABLE-US-00062 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79942 | mm | 0.00677 | printed | TABLE-US-00062 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.1 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00062 or the text next to it |
| f_3 | focal length | position 3 | 29.95479 | mm | 0.12 | printed | TABLE-US-00062 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79942 | mm | 0.015 | printed | TABLE-US-00062 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00062 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
