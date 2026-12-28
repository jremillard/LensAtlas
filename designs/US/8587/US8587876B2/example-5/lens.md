# Zoom lens, 7 elements, 5.08 to 24.89 mm, f/3.53 to 7.12

- lens: US8587876B2/example-5
- source: US8587876B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 24.89
- f_number: 3.53 to 7.12
- half_field_deg: 39.72 to 8.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens having optical path bending member
and image pickup apparatus equipped with same". It has 7 elements and 8 aspheric surfaces. The focal
length is 5.08 to 24.89 mm at f/3.53 to 7.12, with a half field of 39.72 to 8.97 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.08 | 3.53 | 39.715 | 11.29 | 0.88 | 4.11 |
| 2 | 10.7 | 6.52 | 20.03 | 6.49 | 15.36 | 1.66 |
| 3 | 24.89 | 7.12 | 8.975 | 0.17 | 33.63 | 0.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.216 | 1.07 | 1.73077 / 40.51 | element 1, asphere |
| 2 | 8.915 | 1.79 | air | asphere |
| 3 | infinity | 7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 28.919 | 1.76 | 1.92286 / 20.88 | element 2, asphere |
| 6 | -513.186 | d6 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.418 | 2.35 | 1.4971 / 81.56 | element 3, asphere |
| 9 | -40.841 | 0.11 | air | asphere |
| 10 | 6.321 | 3.06 | 1.55332 / 71.68 | element 4 |
| 11 | 16.806 | 0.4 | 1.8 / 29.84 | element 5 |
| 12 | 3.917 | d12 | air |  |
| 13 | 12.842 | 2.84 | 1.4971 / 81.56 | element 6 |
| 14 | -9.729 | d14 | air | asphere |
| 15 | -20 | 0.61 | 1.5311 / 55.91 | element 7, asphere |
| 16 | -20 | 0.35 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.63657E-04 | 1.77497E-05 | -1.81542E-07 |
| 2 | -1.425 | -6.38603E-04 | 2.69705E-05 | 1.09615E-07 |
| 5 | 0 | -4.8645E-05 | 1.37828E-05 | 2.19119E-07 |
| 6 | 0 | -1.25722E-05 | 1.01429E-05 | 4.24691E-07 |
| 8 | 0 | -1.98072E-04 | -9.73181E-07 | 0 |
| 9 | 0 | 3.50148E-04 | 0 | 0 |
| 14 | 0 | 6.32017E-04 | -1.49821E-06 | 0 |
| 15 | 0 | -7.22139E-04 | 2.07229E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.715 deg, position 1 | 3.76 | mm | 0.0752 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.03 deg, position 2 | 4.04 | mm | 0.0808 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 24.89 | mm | 0.0996 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.975 deg, position 3 | 4.04 | mm | 0.0808 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
