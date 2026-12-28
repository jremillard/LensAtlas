# Zoom lens, 12 elements, 6.046 to 29.957 mm, f/3.93 to 4.87

- lens: US8018659B2/example-18
- source: US8018659B2
- example: Numerical Example 18, TABLE-US-00070 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.046 to 29.957
- f_number: 3.93 to 4.87
- half_field_deg: 36.8 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 6 aspheric surfaces. The focal
length is 6.046 to 29.957 mm at f/3.93 to 4.87, with a half field of 36.8 to 7.2 degrees. The table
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
| 1 | 6.04558 | 3.9288 | 36.8 | 0.60348 | 9.44247 | 5.11648 | 4.13795 |
| 2 | 13.53353 | 4.2737 | 16 | 5.37422 | 4.67824 | 3.19734 | 6.06764 |
| 3 | 29.95661 | 4.8656 | 7.2 | 8.6685 | 1.3775 | 1.25573 | 7.99887 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.6145 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 13.0239 | 2.1 | air |  |
| 3 | infinity | 9.5 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.1656 | 0.1 | 1.63494 / 23.22 | element 2, asphere |
| 6 | 9.525 | 2.8 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -32.7902 | d7 | air | asphere |
| 8 | -32.8022 | 0.5 | 1.804 / 46.57 | element 4 |
| 9 | 11.6063 | 0.6 | air |  |
| 10 | -31.9837 | 0.5 | 1.7725 / 49.6 | element 5 |
| 11 | 4.9153 | 1 | 1.8081 / 22.76 | element 6 |
| 12 | 18.158 | 0.4 | air |  |
| 13 | -25.1963 | 0.5 | 1.788 / 47.37 | element 7 |
| 14 | 36.1464 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 12.513 | 1.5 | 1.51633 / 64.14 | element 8, asphere |
| 17 | -43.0156 | d17 | air |  |
| 18 | 15.0982 | 2.2 | 1.7432 / 49.34 | element 9, asphere |
| 19 | -6.5686 | 0.5 | 1.8081 / 22.76 | element 10 |
| 20 | -12.4845 | d20 | air |  |
| 21 | -60.8709 | 0.6 | 2.095 / 29.4 | element 11 |
| 22 | 10.3767 | 7.3472 | air |  |
| 23 | 7.4713 | 2.3 | 1.5254 / 56.25 | element 12, asphere |
| 24 | 40.1581 | 2.66593 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.0291 | -4.4047E-05 | 1.3091E-07 | -1.1089E-08 |
| 6 | 0.1497 | -1.2063E-04 | -2.7557E-06 | 0 |
| 7 | 0.0325 | 2.2798E-05 | -3.3627E-07 | 0 |
| 16 | 0.1348 | -1.899E-04 | -6.2525E-06 | 3.0401E-07 |
| 18 | -0.1035 | -3.0165E-04 | 4.9551E-06 | -2.7005E-07 |
| 23 | -0.1697 | 1.742E-05 | -6.7687E-06 | 7.076E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.04558 | mm | 0.0242 | printed | TABLE-US-00070 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.80009 | mm | 0.006 | printed | TABLE-US-00070 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.8 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00070 or the text next to it |
| f_2 | focal length | position 2 | 13.53353 | mm | 0.0541 | printed | TABLE-US-00070 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.80009 | mm | 0.00677 | printed | TABLE-US-00070 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.0 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00070 or the text next to it |
| f_3 | focal length | position 3 | 29.95661 | mm | 0.12 | printed | TABLE-US-00070 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.80009 | mm | 0.015 | printed | TABLE-US-00070 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00070 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
