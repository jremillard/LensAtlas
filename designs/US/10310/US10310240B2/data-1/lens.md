# Zoom lens, 12 elements, 3.86 to 30.73 mm, f/1.63 to 4

- lens: US10310240B2/data-1
- source: US10310240B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.86 to 30.73
- f_number: 1.63 to 4
- half_field_deg: 61.2 to 8.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 5 aspheric surfaces. The focal length is 3.86 to 30.73
mm at f/1.63 to 4, with a half field of 61.2 to 8.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 3.86 | 1.63 | 61.2 | 0.6 | 48.61 | 1.78 | 2.46 |
| 2 | 14.53 | 2.51 | 16.7 | 26.32 | 10.48 | 4.7 | 11.94 |
| 3 | 30.73 | 4 | 8.04 | 16.38 | 1.8 | 7.19 | 28.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.038 | 2.26 | 1.6968 / 55.5 | element 1 |
| 2 | 69.603 | d2 | air |  |
| 3 | 47.67 | 1.3 | 1.91082 / 35.3 | element 2 |
| 4 | 13.09 | 7.61 | air |  |
| 5 | 466.02 | 0.95 | 1.83481 / 42.7 | element 3 |
| 6 | 52.881 | 3.19 | air |  |
| 7 | -34.709 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | 26.743 | 2.62 | 1.95906 / 17.5 | element 5 |
| 9 | 124.179 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 12.28 | 3.9 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -124.025 | 4.16 | air | asphere |
| 13 | 22.367 | 0.5 | 1.8061 / 33.3 | element 7 |
| 14 | 11.899 | 1.17 | air |  |
| 15 | 16.875 | 0.5 | 2.00069 / 25.5 | element 8 |
| 16 | 11.773 | 4.78 | 1.4971 / 81.6 | element 9 |
| 17 | -24.562 | 0.45 | air | asphere |
| 18 | 10.407 | 2.5 | 1.59522 / 67.7 | element 10 |
| 19 | 27.247 | d19 | air |  |
| 20 | -437.946 | 0.5 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 7.84 | d21 | air | asphere |
| 22 | 39.802 | 1.89 | 1.59522 / 67.7 | element 12 |
| 23 | -20.199 | 4.01 | air |  |
| 24 | infinity | 1.99 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.321252 | -2.43022E-05 | -4.09554E-08 | -6.57816E-10 | -4.37261E-12 |
| 12 | 0 | 3.40354E-05 | -3.53503E-08 | -9.53608E-10 | 0 |
| 17 | 1.10167 | -2.56689E-06 | 5.35569E-08 | -7.34329E-10 | 7.10741E-12 |
| 20 | -52013.5 | -1.16004E-04 | 3.94426E-06 | -3.02893E-07 | 7.32199E-09 |
| 21 | 0 | 7.34718E-05 | -2.89091E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.86 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.82 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 61.2 deg, position 1 | 4.3 | mm | 0.086 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.53 | mm | 0.0581 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.82 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.7 deg, position 2 | 4.3 | mm | 0.086 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 30.73 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.82 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.04 deg, position 3 | 4.3 | mm | 0.086 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 5.78912): the patent prints one BF for all zoom positions;
  the rounded table spaces and radii move the paraxial focus by up to 0.08 mm.
