# Zoom lens, 9 elements, 6.008 to 14.497 mm, f/2.85 to 4.37

- lens: US7177094B2/example-5
- source: US7177094B2
- example: Example 5, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.008 to 14.497
- f_number: 2.85 to 4.37
- half_field_deg: 32.6 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 4 aspheric surfaces. The focal length is 6.008 to 14.497 mm at
f/2.85 to 4.37, with a half field of 32.6 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.00754 | 2.8495 | 32.6 | 14.07403 | 1.39969 | 6.73599 |
| 2 | 9.32975 | 3.5727 | 21.6 | 7.43206 | 9.03177 | 5.75394 |
| 3 | 14.49731 | 4.37 | 13.9 | 1.49953 | 6.40046 | 14.3098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.986 | 1.2 | 1.7859 / 44.2 | element 1 |
| 2 | 8.3182 | 2.9 | air |  |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 72.7266 | 0.9 | 1.58313 / 59.38 | element 2 |
| 6 | 5.2266 | 0.44 | air | asphere |
| 7 | 7.1726 | 1.9 | 1.834 / 37.16 | element 3 |
| 8 | 22.4388 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 5.2528 | 2.5 | 1.7432 / 49.34 | element 4, asphere |
| 11 | 10 | 0.7 | 1.84666 / 23.78 | element 5 |
| 12 | 4.6454 | 0.8 | air |  |
| 13 | 13.3752 | 1.5 | 1.72916 / 54.68 | element 6 |
| 14 | -37.9999 | d14 | air |  |
| 15 | 10.5633 | 1.4 | 1.48749 / 70.23 | element 7, asphere |
| 16 | 15.0339 | d16 | air |  |
| 17 | 38.6419 | 2.1 | 1.7432 / 49.34 | element 8, asphere |
| 18 | -11 | 0.8 | 1.84666 / 23.78 | element 9 |
| 19 | -30.508 | 0.66 | air |  |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.3598 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -6.0228E-04 | -1.9006E-05 | 4.0887E-07 | -4.9789E-08 |
| 10 | 0 | -2.8288E-04 | -4.3087E-06 | -4.8342E-07 | 0 |
| 15 | 0 | 1.4603E-05 | -9.3569E-08 | 2.0899E-07 | 0 |
| 17 | 0 | -1.8274E-04 | 1.4781E-06 | -1.265E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00754 | mm | 0.024 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.6 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 9.32975 | mm | 0.0373 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.6 deg, position 2 | 3.65 | mm | 0.073 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 14.49731 | mm | 0.058 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.9 deg, position 3 | 3.65 | mm | 0.073 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
