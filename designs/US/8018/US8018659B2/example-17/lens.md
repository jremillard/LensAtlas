# Zoom lens, 12 elements, 6.047 to 29.959 mm, f/3.93 to 4.82

- lens: US8018659B2/example-17
- source: US8018659B2
- example: Numerical Example 17, TABLE-US-00066 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.047 to 29.959
- f_number: 3.93 to 4.82
- half_field_deg: 36.8 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 6 aspheric surfaces. The focal
length is 6.047 to 29.959 mm at f/3.93 to 4.82, with a half field of 36.8 to 7.2 degrees. The table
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

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.04738 | 3.9288 | 36.8 | 0.60051 | 9.46571 | 5.22371 | 4.17404 |
| 2 | 13.53474 | 4.241 | 16 | 5.3934 | 4.67549 | 3.31714 | 6.08801 |
| 3 | 29.95923 | 4.8167 | 7.2 | 8.6799 | 1.38634 | 1.36251 | 8.03548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.555 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 14.3812 | 1.9 | air |  |
| 3 | infinity | 9.5 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.384 | 0.1 | 1.63494 / 23.22 | element 2, asphere |
| 6 | 9.5949 | 2.8 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -33.9738 | d7 | air | asphere |
| 8 | -110.3976 | 0.5 | 1.804 / 46.57 | element 4 |
| 9 | 13.9738 | 0.4 | air |  |
| 10 | -42.2586 | 0.5 | 1.788 / 47.37 | element 5 |
| 11 | 21.6286 | 0.4 | air |  |
| 12 | -14.6928 | 0.5 | 1.7725 / 49.6 | element 6 |
| 13 | 4.6945 | 1 | 1.8081 / 22.76 | element 7 |
| 14 | 16.5493 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 11.7378 | 1.5 | 1.51633 / 64.14 | element 8, asphere |
| 17 | -40.268 | d17 | air |  |
| 18 | 14.724 | 2.2 | 1.7432 / 49.34 | element 9, asphere |
| 19 | -6.4219 | 0.5 | 1.8081 / 22.76 | element 10 |
| 20 | -12.4275 | d20 | air |  |
| 21 | -86.9726 | 0.6 | 2.095 / 29.4 | element 11 |
| 22 | 8.153 | 6.9787 | air |  |
| 23 | 7.8706 | 3 | 1.5254 / 56.25 | element 12, asphere |
| 24 | -31.6596 | 2.56393 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.7994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.0342 | -5.1096E-05 | 3.9696E-08 | -1.1548E-08 |
| 6 | 0.2138 | -8.0734E-05 | -1.9246E-06 | 0 |
| 7 | 0.0411 | 2.5206E-05 | -3.6405E-07 | 0 |
| 16 | 0.1251 | -2.2276E-04 | -4.1935E-06 | 1.3656E-07 |
| 18 | -0.0925 | -3.2272E-04 | 4.4236E-06 | -2.4013E-07 |
| 23 | -0.1594 | 8.6051E-06 | -5.3997E-06 | 2.9886E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.04738 | mm | 0.0242 | printed | TABLE-US-00066 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7994 | mm | 0.006 | printed | TABLE-US-00066 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.8 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00066 or the text next to it |
| f_2 | focal length | position 2 | 13.53474 | mm | 0.0541 | printed | TABLE-US-00066 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7994 | mm | 0.00677 | printed | TABLE-US-00066 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.0 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00066 or the text next to it |
| f_3 | focal length | position 3 | 29.95923 | mm | 0.12 | printed | TABLE-US-00066 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7994 | mm | 0.015 | printed | TABLE-US-00066 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00066 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
