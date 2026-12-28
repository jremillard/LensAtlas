# Zoom lens, 21 elements, 28 to 220 mm, f/4.12 to 6.49

- lens: US11768361B2/example-6
- source: US11768361B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 220
- f_number: 4.12 to 6.49
- half_field_deg: 34.16 to 5.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 21 elements and 2 aspheric surfaces. The focal length is 28 to 220 mm at f/4.12 to 6.49, with a
half field of 34.16 to 5.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d24 | d29 | d32 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28 | 4.12 | 34.16 | 0.75 | 24.14 | 3 | 11.68 | 5.25 | 8.48 | 11.43 |
| 2 | 70 | 5.4 | 17.18 | 26.69 | 11.38 | 2.97 | 5.61 | 5.21 | 12.35 | 28.68 |
| 3 | 220 | 6.49 | 5.62 | 67.57 | 2.35 | 2 | 1 | 1.5 | 27.9 | 26.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.902 | 2 | 1.90366 / 31.3 | element 1 |
| 2 | 70.024 | 7.7 | 1.497 / 81.5 | element 2 |
| 3 | 721.865 | 0.15 | air |  |
| 4 | 68.2 | 7.25 | 1.497 / 81.5 | element 3 |
| 5 | 606.641 | d5 | air |  |
| 6 | 606.644 | 1.5 | 1.8515 / 40.8 | element 4 |
| 7 | 25.291 | 4.16 | air |  |
| 8 | -101.202 | 1.4 | 1.53775 / 74.7 | element 5 |
| 9 | 29.065 | 3.84 | 1.89286 / 20.4 | element 6 |
| 10 | -764.565 | 1.45 | air |  |
| 11 | -45.176 | 1.2 | 1.83481 / 42.7 | element 7 |
| 12 | 176.271 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 34.823 | 3.18 | 1.58144 / 40.8 | element 8 |
| 15 | -70.817 | 0.2 | air |  |
| 16 | 30.878 | 3.55 | 1.60342 / 38 | element 9 |
| 17 | -56.409 | 1 | 1.95375 / 32.3 | element 10 |
| 18 | 38.938 | 1.02 | air |  |
| 19 | 39.816 | 1 | 2.001 / 29.1 | element 11 |
| 20 | 20.275 | 3.83 | 1.717 / 47.9 | element 12 |
| 21 | -71.673 | d21 | air |  |
| 22 | -26.968 | 2.9 | 1.9165 / 31.6 | element 13 |
| 23 | -13.925 | 1 | 1.801 / 35 | element 14 |
| 24 | -297.709 | d24 | air |  |
| 25 | 55.1 | 5.35 | 1.58313 / 59.4 | element 15, asphere |
| 26 | -36.088 | 2.85 | air | asphere |
| 27 | 138.847 | 1.5 | 1.85478 / 24.8 | element 16 |
| 28 | 47.891 | 9.99 | 1.43875 / 94.7 | element 17 |
| 29 | -26.107 | d29 | air |  |
| 30 | 4536.734 | 4.25 | 2.00069 / 25.5 | element 18 |
| 31 | -29.924 | 1.35 | 1.8919 / 37.1 | element 19 |
| 32 | 35.629 | d32 | air |  |
| 33 | -23.054 | 1.5 | 1.9165 / 31.6 | element 20 |
| 34 | -99.305 | 5.29 | 1.89286 / 20.4 | element 21 |
| 35 | -33.974 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | -4.62964E-06 | 4.48621E-08 | 1.40226E-10 | -3.60276E-13 | 2.30562E-15 |
| 26 | 0 | 1.94445E-05 | 4.39314E-08 | 1.3814E-10 | 1.74595E-13 | 1.31257E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.43 | mm | 0.0457 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.16 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.68 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.18 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 220 | mm | 0.88 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.01 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.62 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 16.973), `ih_2` (calculated 22.224), `ih_3` (calculated
  23.136): the printed height is that without distortion.
