# Zoom lens, 12 elements, 12.247 to 84.602 mm, f/3.97 to 6.14

- lens: US9052496B2/example-3
- source: US9052496B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.247 to 84.602
- f_number: 3.97 to 6.14
- half_field_deg: 42.3 to 7.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS IMAGING CORP. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 10 aspheric surfaces. The focal length is 12.247 to 84.602 mm at
f/3.97 to 6.14, with a half field of 42.3 to 7.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.247 | 3.971 | 42.3 | 0.5 | 7.643 | 5 | 1.245 | 3.136 |
| 2 | 28.002 | 5.535 | 21.15 | 9.477 | 5.36 | 1 | 4.254 | 15.063 |
| 3 | 84.602 | 6.138 | 7.3 | 33.036 | 1 | 1 | 6.857 | 20.653 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.045 | 1.4 | 2.00069 / 25.46 | element 1 |
| 2 | 37.338 | 5.1 | 1.497 / 81.61 | element 2 |
| 3 | 266.383 | 0.1 | air |  |
| 4 | 36.947 | 4 | 1.497 / 81.61 | element 3 |
| 5 | 113.697 | d5 | air |  |
| 6 | 46.864 | 1.2 | 1.883 / 40.76 | element 4 |
| 7 | 8.223 | 5.087 | air |  |
| 8 | -17.424 | 1.1 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 40.986 | 0.1 | air | asphere |
| 10 | 45.911 | 2 | 1.94595 / 17.98 | element 6 |
| 11 | -57.159 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.566 | 4.957 | 1.497 / 81.54 | element 7, asphere |
| 14 | -44.397 | 0.173 | air | asphere |
| 15 | 13.646 | 3.918 | 1.497 / 81.61 | element 8 |
| 16 | -15.752 | 0.8 | 1.90366 / 31.32 | element 9 |
| 17 | -87.539 | 0.1 | air |  |
| 18 | 113.088 | 1.7 | 1.76802 / 49.24 | element 10, asphere |
| 19 | 73.379 | d19 | air | asphere |
| 20 | 88.795 | 0.8 | 1.83441 / 37.28 | element 11, asphere |
| 21 | 15.658 | d21 | air | asphere |
| 22 | -256.424 | 5.276 | 1.4971 / 81.56 | element 12, asphere |
| 23 | -18.331 | 14.737 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -5.6373E-04 | 1.7822E-05 | -4.7379E-07 | 6.0826E-09 | 0 |
| 9 | 0 | -5.5856E-04 | 1.9459E-05 | -5.2477E-07 | 7.0911E-09 | 0 |
| 13 | 0 | -8.1E-05 | 5.2425E-07 | -3.7122E-08 | 4.5E-10 | -1.597E-12 |
| 14 | 0 | -9.429E-05 | 2.3854E-06 | -6.4913E-08 | 4.7975E-10 | 2.47E-12 |
| 18 | 0 | -2.1094E-04 | 9.5687E-06 | -2.3448E-07 | 0 | 0 |
| 19 | 0 | 1.6006E-04 | 1.1727E-05 | -1.4875E-07 | 0 | 0 |
| 20 | 0 | -8.8376E-05 | -2.736E-06 | -2.1134E-08 | 2.5E-09 | 0 |
| 21 | 0 | -5.5452E-05 | -4.5732E-06 | 2.0582E-08 | 1.2856E-09 | 0 |
| 22 | 0 | -2.3579E-05 | 4.9528E-07 | -1.6664E-09 | 4.736E-13 | 0 |
| 23 | 0 | -9.3071E-06 | 2.3579E-07 | 1.2742E-09 | -7.4127E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.247 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.737 | mm | 0.0589 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.3 deg, position 1 | 10.1 | mm | 0.202 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 28.002 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.737 | mm | 0.0589 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 84.602 | mm | 0.338 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.737 | mm | 0.0589 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
