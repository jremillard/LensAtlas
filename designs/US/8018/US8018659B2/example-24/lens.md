# Zoom lens, 13 elements, 6.05 to 29.959 mm, f/3.66 to 5.9

- lens: US8018659B2/example-24
- source: US8018659B2
- example: Numerical Example 24, TABLE-US-00094 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 29.959
- f_number: 3.66 to 5.9
- half_field_deg: 35.8 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 13 elements and 8 aspheric surfaces. The focal
length is 6.05 to 29.959 mm at f/3.66 to 5.9, with a half field of 35.8 to 7.2 degrees. The table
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

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05046 | 3.6576 | 35.8 | 0.59947 | 9.1302 | 9.43961 | 2.56981 | 4.91232 |
| 2 | 13.53723 | 4.6355 | 16 | 5.27803 | 4.44018 | 4.42137 | 7.3536 | 5.12296 |
| 3 | 29.95923 | 5.9 | 7.2 | 9.03111 | 0.69854 | 1.29819 | 14.12437 | 1.49941 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.49 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 12.9588 | 2.5 | air |  |
| 3 | infinity | 10.8 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.0459 | 3.1 | 1.883 / 40.76 | element 2, asphere |
| 6 | -16.4288 | 0.1 | 1.63494 / 23.22 | element 3, asphere |
| 7 | -32.5464 | d7 | air | asphere |
| 8 | 252.349 | 0.5 | 1.83481 / 42.71 | element 4 |
| 9 | 9.3166 | 1.5 | air | asphere |
| 10 | -12.3324 | 0.5 | 1.8061 / 40.92 | element 5 |
| 11 | 11.298 | 1.4 | 1.94595 / 17.98 | element 6 |
| 12 | -441.8492 | d12 | air |  |
| 13 | 30.1763 | 0.8 | 1.51633 / 64.14 | element 7 |
| 14 | -28.7546 | 0.6 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 8.3928 | 2.5 | 1.83481 / 42.71 | element 8, asphere |
| 17 | -70.8081 | 0.15 | air | asphere |
| 18 | 10.3484 | 1.6 | 1.6968 / 55.53 | element 9 |
| 19 | -66.3933 | 0.5 | 2.00069 / 25.46 | element 10 |
| 20 | 5.5866 | d20 | air |  |
| 21 | 9.7104 | 1.6 | 1.5254 / 56.25 | element 11, asphere |
| 22 | 345.4467 | d22 | air |  |
| 23 | -14.349 | 0.6 | 2.14352 / 17.77 | element 12, asphere |
| 24 | 58.074 | 2.2 | 1.48749 / 70.23 | element 13 |
| 25 | -7.1885 | 0.6 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.7998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.0658 | -4.3392E-06 | -5.9564E-07 | -1.4972E-08 |
| 6 | -0.015 | -3.5062E-06 | -1.7952E-06 | 2.2143E-08 |
| 7 | -0.0527 | 8.2245E-05 | -7.4191E-07 | -2.2285E-08 |
| 9 | -0.9594 | 9.444E-05 | 1.6312E-05 | -4.265E-08 |
| 16 | -0.6101 | -4.7649E-05 | 1.38E-05 | -5.9754E-07 |
| 17 | -0.1855 | 3.0502E-05 | 1.4902E-05 | -7.8633E-07 |
| 21 | 0.0493 | -2.1455E-04 | 1.6827E-05 | -6.3363E-07 |
| 23 | 0.2922 | 2.581E-05 | -1.7186E-05 | 5.9855E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05046 | mm | 0.0242 | printed | TABLE-US-00094 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79977 | mm | 0.006 | printed | TABLE-US-00094 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.8 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00094 or the text next to it |
| f_2 | focal length | position 2 | 13.53723 | mm | 0.0541 | printed | TABLE-US-00094 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79977 | mm | 0.00677 | printed | TABLE-US-00094 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.0 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00094 or the text next to it |
| f_3 | focal length | position 3 | 29.95923 | mm | 0.12 | printed | TABLE-US-00094 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79977 | mm | 0.015 | printed | TABLE-US-00094 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00094 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.830153): patent repeats one BF (the last thickness) for
  all positions; the middle-position spaces put the paraxial focus at 0.830.
