# Zoom lens, 13 elements, 6.061 to 29.957 mm, f/3.64 to 5.9

- lens: US8018659B2/example-11
- source: US8018659B2
- example: Numerical Example 11, TABLE-US-00042 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.061 to 29.957
- f_number: 3.64 to 5.9
- half_field_deg: 36.7 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 13 elements and 7 aspheric surfaces. The focal
length is 6.061 to 29.957 mm at f/3.64 to 5.9, with a half field of 36.7 to 7.2 degrees. The table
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.06124 | 3.6364 | 36.7 | 0.59769 | 8.88866 | 6.82073 | 3.98911 | 4.96853 |
| 2 | 13.53624 | 3.9517 | 15.5 | 5.73203 | 3.77014 | 5.76455 | 4.58771 | 5.41533 |
| 3 | 29.95741 | 5.9 | 7.2 | 8.08721 | 1.3989 | 1.19484 | 13.08294 | 1.50088 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.708 | 1 | 2.0033 / 28.27 | element 1 |
| 2 | 13.4226 | 1.7 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.7 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 35.382 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -13.8568 | 0.1 | 1.63494 / 23.22 | element 3, asphere |
| 7 | -24.8919 | 0.15 | air | asphere |
| 8 | 18.7117 | 1.8 | 1.816 / 46.62 | element 4 |
| 9 | -989.9236 | d9 | air |  |
| 10 | -35.1124 | 0.5 | 1.83481 / 42.71 | element 5 |
| 11 | 11.271 | 1.1 | air | asphere |
| 12 | -16.1577 | 0.5 | 1.8061 / 40.92 | element 6 |
| 13 | 9.1476 | 1.3 | 1.94595 / 17.98 | element 7 |
| 14 | 137.031 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.0346 | 2.5 | 1.83481 / 42.71 | element 8, asphere |
| 17 | -20.8366 | 0.15 | air | asphere |
| 18 | 13.2227 | 1.6 | 1.6968 / 55.53 | element 9 |
| 19 | -21.0493 | 0.5 | 2.00069 / 25.46 | element 10 |
| 20 | 4.2655 | d20 | air |  |
| 21 | 10.9804 | 1.6 | 1.5254 / 56.25 | element 11, asphere |
| 22 | -232.4414 | d22 | air |  |
| 23 | -362.5642 | 0.6 | 2.043 / 39 | element 12 |
| 24 | 14.2643 | 3 | 1.51742 / 52.43 | element 13 |
| 25 | -10.6048 | 0.6 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.7993 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3278 | 2.9173E-06 | -2.0925E-06 | 4.253E-08 |
| 6 | 0.0479 | 4.8113E-05 | -1.1149E-05 | 3.7818E-07 |
| 7 | -0.0187 | -7.3529E-06 | -6.6541E-07 | -1.3661E-08 |
| 11 | -0.8871 | 5.3951E-05 | 5.7536E-06 | 6.4825E-09 |
| 16 | -0.5942 | -6.8115E-05 | 1.0907E-07 | 7.412E-08 |
| 17 | -0.7628 | 4.5611E-04 | -1.0355E-05 | 3.5572E-07 |
| 21 | -0.7169 | 2.7279E-05 | -5.1868E-06 | 1.8491E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06124 | mm | 0.0242 | printed | TABLE-US-00042 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79928 | mm | 0.006 | printed | TABLE-US-00042 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00042 or the text next to it |
| f_2 | focal length | position 2 | 13.53624 | mm | 0.0541 | printed | TABLE-US-00042 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79928 | mm | 0.00677 | printed | TABLE-US-00042 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00042 or the text next to it |
| f_3 | focal length | position 3 | 29.95741 | mm | 0.12 | printed | TABLE-US-00042 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79928 | mm | 0.015 | printed | TABLE-US-00042 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00042 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
