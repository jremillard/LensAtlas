# Zoom lens, 12 elements, 8.16 to 15.68 mm, f/4.08 to 5.77

- lens: US8169714B2/example-5
- source: US8169714B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.16 to 15.68
- f_number: 4.08 to 5.77
- half_field_deg: 55.95 to 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system and image pickup
apparatus using the same". It has 12 elements and 6 aspheric surfaces. The focal length is 8.16 to
15.68 mm at f/4.08 to 5.77, with a half field of 55.95 to 34.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d21 |
|---|---|---|---|---|---|
| 1 | 8.16 | 4.08 | 55.95 | 24.031 | 17.323 |
| 2 | 15.68 | 5.77 | 34.6 | 1.5 | 29.738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 269.996 | 2.5 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 9.731 | 8.809 | air | asphere |
| 3 | -30.47 | 1.9 | 1.5831 / 59.38 | element 2, asphere |
| 4 | 62.995 | 2.657 | air | asphere |
| 5 | 24.49 | 3.807 | 1.8052 / 25.42 | element 3 |
| 6 | 226.586 | d6 | air |  |
| 7 | 55.084 | 1.94 | 1.5629 / 50.41 | element 4 |
| 8 | -96.146 | 3.921 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 18.267 | 2.365 | 1.658 / 47.78 | element 5 |
| 11 | 18.806 | 2.281 | 1.6386 / 33.83 | element 6 |
| 12 | 349.721 | 1.551 | air |  |
| 13 | 21.858 | 2.397 | 1.4875 / 70.23 | element 7 |
| 14 | -35.685 | 0.9 | 1.9037 / 31.32 | element 8 |
| 15 | 12.087 | 7.638 | 1.497 / 81.54 | element 9 |
| 16 | -16.936 | 0.2 | air |  |
| 17 | -32.946 | 2.921 | 1.6129 / 37 | element 10 |
| 18 | -11.868 | 1 | 1.883 / 40.76 | element 11 |
| 19 | 54.435 | 0.35 | air |  |
| 20 | 22.777 | 5.755 | 1.5825 / 59.32 | element 12, asphere |
| 21 | -21.28 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 187.82 | 1.683E-05 | -1.173E-07 | 4.407E-10 | -5.779E-13 | 0 |
| 2 | -0.988 | -6.429E-05 | 6.826E-08 | -4.804E-09 | 4.02E-11 | -7.592E-14 |
| 3 | -0.6094 | 4.891E-06 | 1.699E-07 | -2.416E-10 | 5.664E-13 | 0 |
| 4 | 0 | 1.132E-04 | 4.594E-07 | -3.55E-10 | -8.878E-12 | 0 |
| 20 | 0 | -1.53E-05 | 7.722E-07 | 2.27E-10 | 1.883E-11 | 0 |
| 21 | -3.326 | 2.344E-05 | 8.464E-07 | -2.149E-09 | 9.076E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.323 | mm | 0.0693 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.95 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15.68 | mm | 0.0627 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.738 | mm | 0.119 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.6 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
