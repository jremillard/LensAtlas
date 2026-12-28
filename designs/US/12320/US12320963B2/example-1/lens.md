# Zoom lens, 17 elements, 11.33 to 23.3 mm, f/4.08 to 4.12

- lens: US12320963B2/example-1
- source: US12320963B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 23.3
- f_number: 4.08 to 4.12
- half_field_deg: 59.63 to 42.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and 5 aspheric surfaces. The focal length is 11.33 to 23.3 mm at f/4.08 to
4.12, with a half field of 59.63 to 42.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d26 | d28 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.08 | 59.63 | 31.08 | 1.4 | 10.82 | 0.8 | 13.63 |
| 2 | 17.56 | 4.08 | 50.7 | 13.08 | 2.76 | 9.46 | 8.28 | 16.01 |
| 3 | 23.3 | 4.12 | 42.88 | 6.86 | 3.05 | 9.16 | 19.88 | 14.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.172 | 2.1 | 1.76385 / 48.5 | element 1 |
| 2 | 22.116 | 5.35 | air |  |
| 3 | 43.332 | 2.6 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 20.04 | 7.86 | air | asphere |
| 5 | 46.62 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | 20.811 | 8.63 | air |  |
| 7 | -72.638 | 1.2 | 1.43875 / 94.7 | element 4 |
| 8 | 28.416 | 3.02 | air |  |
| 9 | 31.708 | 4.25 | 1.72047 / 34.7 | element 5 |
| 10 | 299.251 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 20.518 | 0.9 | 1.90043 / 37.4 | element 6 |
| 13 | 14.081 | 5.42 | 1.51633 / 64.1 | element 7 |
| 14 | -41.681 | 1.39 | air |  |
| 15 | -45.264 | 0.7 | 1.79952 / 42.2 | element 8 |
| 16 | 17.644 | 2.65 | 2.00069 / 25.5 | element 9 |
| 17 | 53.947 | 1 | air |  |
| 18 | infinity | 1.25 | air |  |
| 19 | 18.253 | 0.8 | 1.95375 / 32.3 | element 10 |
| 20 | 12.998 | 7.21 | 1.497 / 81.5 | element 11 |
| 21 | -21.295 | 0.8 | 1.72916 / 54.7 | element 12 |
| 22 | 45.323 | 0.15 | air |  |
| 23 | 19.97 | 5.19 | 1.43875 / 94.7 | element 13 |
| 24 | -54.434 | 0.15 | air |  |
| 25 | 29.74 | 4.95 | 1.497 / 81.5 | element 14, asphere |
| 26 | -37.767 | d26 | air | asphere |
| 27 | 50.182 | 0.75 | 1.72916 / 54.7 | element 15 |
| 28 | 26.486 | d28 | air |  |
| 29 | -18.815 | 1.5 | 1.854 / 40.4 | element 16 |
| 30 | -37.763 | d30 | air | asphere |
| 31 | -568.191 | 6.05 | 1.497 / 81.5 | element 17 |
| 32 | -38.524 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.52315E-05 | -2.85004E-07 | 8.08696E-10 | -1.6237E-12 | 2.19074E-15 | -1.39196E-18 |
| 4 | -0.700172 | 8.26202E-05 | -2.3613E-07 | -1.14795E-10 | 2.29302E-12 | -5.42273E-15 | 3.67687E-18 |
| 25 | 0 | -4.19009E-05 | -1.88923E-07 | 2.54663E-09 | -2.45675E-11 | 1.85699E-13 | 0 |
| 26 | 0 | -3.92596E-06 | -2.00765E-07 | 4.34769E-09 | -4.17031E-11 | 2.70334E-13 | 0 |
| 30 | 0 | 3.55737E-05 | 8.04633E-08 | -5.06048E-11 | -1.92129E-12 | 1.00728E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.63 | mm | 0.0545 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.63 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.56 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.01 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.26 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 17.5771): printed 21.64 is the sensor half diagonal; with
  the wide-end distortion the 59.63 deg ray lands near 17.6 (at tele 42.88 deg it matches).
