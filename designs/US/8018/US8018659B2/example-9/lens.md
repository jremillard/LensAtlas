# Zoom lens, 14 elements, 6.053 to 29.959 mm, f/3.73 to 5.9

- lens: US8018659B2/example-9
- source: US8018659B2
- example: Numerical Example 9, TABLE-US-00034 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.053 to 29.959
- f_number: 3.73 to 5.9
- half_field_deg: 36.7 to 7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 14 elements and 5 aspheric surfaces. The focal
length is 6.053 to 29.959 mm at f/3.73 to 5.9, with a half field of 36.7 to 7 degrees. The table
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

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05257 | 3.7268 | 36.7 | 0.59951 | 8.96358 | 6.84353 | 3.78753 | 5.1412 |
| 2 | 13.53379 | 4.135 | 15.5 | 5.55504 | 4.00669 | 5.63867 | 3.73038 | 6.40501 |
| 3 | 29.9589 | 5.9 | 7 | 8.16832 | 1.39485 | 1.19768 | 12.57587 | 1.99875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.3282 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 12.9429 | 2.2 | air |  |
| 3 | infinity | 9.5 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 31.8226 | 2.1 | 1.7432 / 49.34 | element 2 |
| 6 | -27.8686 | 0.15 | air |  |
| 7 | 25.7898 | 0.1 | 1.66 / 20 | element 3, asphere |
| 8 | 14.2746 | 2 | 1.8061 / 40.92 | element 4 |
| 9 | -57.4157 | d9 | air |  |
| 10 | -305.8191 | 0.5 | 1.83481 / 42.71 | element 5 |
| 11 | 12.1796 | 1.2 | air | asphere |
| 12 | -14.24 | 0.5 | 1.83481 / 42.71 | element 6 |
| 13 | 8.2434 | 1.3 | 1.94595 / 17.98 | element 7 |
| 14 | 39.4168 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 7.6683 | 2.3 | 1.8061 / 40.92 | element 8, asphere |
| 17 | -33.7722 | 0.15 | air | asphere |
| 18 | 8.7575 | 2.4 | 1.6968 / 55.53 | element 9 |
| 19 | -9.0483 | 0.2 | 1.66 / 20 | element 10 |
| 20 | -18.2673 | 0.5 | 2.095 / 29.4 | element 11 |
| 21 | 5.4018 | d21 | air |  |
| 22 | 10.1788 | 1.6 | 1.5254 / 56.25 | element 12, asphere |
| 23 | 42.8427 | d23 | air |  |
| 24 | 18.789 | 0.6 | 2.095 / 29.4 | element 13 |
| 25 | 8.715 | 2.3 | 1.51742 / 52.43 | element 14 |
| 26 | -33.205 | 1 | air |  |
| 27 | infinity | 0.8675 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.9995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.028 | -1.0789E-05 | 6.7761E-08 | -1.1595E-09 |
| 11 | -0.8917 | 5.5318E-05 | 1.1312E-05 | -1.5162E-07 |
| 16 | -0.6055 | 2.0776E-04 | 2.3572E-06 | 1.7315E-06 |
| 17 | -0.8693 | 4.6319E-04 | -3.8045E-06 | 2.8622E-06 |
| 22 | -0.6715 | -9.5864E-05 | 1.1837E-06 | -7.0698E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05257 | mm | 0.0242 | printed | TABLE-US-00034 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99949 | mm | 0.006 | printed | TABLE-US-00034 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00034 or the text next to it |
| f_2 | focal length | position 2 | 13.53379 | mm | 0.0541 | printed | TABLE-US-00034 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99949 | mm | 0.00677 | printed | TABLE-US-00034 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00034 or the text next to it |
| f_3 | focal length | position 3 | 29.9589 | mm | 0.12 | printed | TABLE-US-00034 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99949 | mm | 0.015 | printed | TABLE-US-00034 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.0 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
