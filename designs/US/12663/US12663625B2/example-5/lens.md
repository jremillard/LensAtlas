# Zoom lens, 19 elements, 24.72 to 72.71 mm, f/2.88 to 2.91

- lens: US12663625B2/example-5
- source: US12663625B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 72.71
- f_number: 2.88 to 2.91
- half_field_deg: 38.63 to 16.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements and 4 aspheric surfaces. The focal length is 24.72 to 72.71 mm at f/2.88 to 2.91, with a
half field of 38.63 to 16.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d28 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 2.88 | 38.63 | 0.8 | 23.13 | 1.33 | 16.46 | 13.38 |
| 2 | 54 | 2.89 | 21.83 | 19.98 | 4.61 | 3.15 | 12.35 | 30.66 |
| 3 | 72.71 | 2.91 | 16.57 | 32.04 | 2.56 | 1.28 | 13.77 | 36.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.959 | 2.1 | 1.85478 / 24.8 | element 1 |
| 2 | 109.187 | 5.9 | 1.72916 / 54.7 | element 2 |
| 3 | 859.737 | 0.15 | air |  |
| 4 | 66.22 | 7.47 | 1.59522 / 67.7 | element 3 |
| 5 | 369.275 | d5 | air |  |
| 6 | 89.15 | 1.3 | 1.883 / 40.8 | element 4 |
| 7 | 19.271 | 8.49 | air |  |
| 8 | -133.903 | 1.1 | 1.59522 / 67.7 | element 5 |
| 9 | 38.612 | 3.96 | 1.85478 / 24.8 | element 6 |
| 10 | -222.314 | 3.32 | air |  |
| 11 | -41.614 | 5.26 | 1.65412 / 39.7 | element 7 |
| 12 | -15.847 | 1.05 | 1.76385 / 48.5 | element 8 |
| 13 | -84.865 | d13 | air | asphere |
| 14 | infinity | 0.4 | air | stop |
| 15 | 35.646 | 3.2 | 2.001 / 29.1 | element 9 |
| 16 | 105.214 | 2.33 | air |  |
| 17 | 38.313 | 1.1 | 1.883 / 40.8 | element 10 |
| 18 | 20.483 | 7.35 | 1.59522 / 67.7 | element 11 |
| 19 | -114.739 | 3.2 | air |  |
| 20 | -33.078 | 1.05 | 1.77047 / 29.7 | element 12, asphere |
| 21 | 35.275 | 3.89 | 1.497 / 81.5 | element 13 |
| 22 | -458.384 | 1.76 | air |  |
| 23 | 28.726 | 6.88 | 1.59522 / 67.7 | element 14 |
| 24 | -89.764 | 0.35 | air |  |
| 25 | 35.115 | 5 | 1.59522 / 67.7 | element 15 |
| 26 | -79.121 | 0.15 | air |  |
| 27 | -4026.92 | 1.7 | 1.854 / 40.4 | element 16, asphere |
| 28 | 118.939 | d28 | air | asphere |
| 29 | 61.496 | 0.9 | 1.804 / 46.5 | element 17 |
| 30 | 25.279 | d30 | air |  |
| 31 | -88.401 | 1.4 | 1.6134 / 44.3 | element 18 |
| 32 | 32.848 | 7.96 | 2.0033 / 28.3 | element 19 |
| 33 | 198.042 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -5.8929E-06 | 7.20737E-10 | -3.2703E-11 | -1.4723E-15 | 2.60321E-17 |
| 20 | 0 | 3.85594E-06 | 1.8055E-08 | -2.20012E-11 | -2.64873E-13 | 7.24324E-16 |
| 27 | 0 | -3.06143E-05 | 9.85581E-09 | 3.30039E-10 | -6.90894E-13 | -9.71715E-16 |
| 28 | 0 | -6.70785E-06 | 3.40841E-08 | 1.61547E-10 | 4.28046E-13 | -3.68131E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.38 | mm | 0.0535 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.63 deg, position 1 | 19.75 | mm | 0.395 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.66 | mm | 0.123 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.83 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 72.71 | mm | 0.291 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.76 | mm | 0.147 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.57 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 18.1155), `ih_2` (calculated 22.4069), `ih_3` (calculated
  22.7363): the printed height is that without distortion.
