# Zoom lens, 14 elements, 10.3 to 17.46 mm, f/4.64 to 5.8

- lens: US9377606B2/example-1
- source: US9377606B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 17.46
- f_number: 4.64 to 5.8
- half_field_deg: 52.92 to 37.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device including
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 10.3 to 17.46 mm at
f/4.64 to 5.8, with a half field of 52.92 to 37.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.64 | 52.92 | 17.35 | 1.2 | 4.85 | 35.35 |
| 2 | 13.78 | 5.18 | 44.69 | 7.56 | 1.57 | 4.48 | 42.1 |
| 3 | 17.46 | 5.8 | 37.98 | 1.37 | 2.05 | 4 | 48.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.393 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 19.774 | 0.21 | air |  |
| 3 | 19.623 | 2.2 | 1.52996 / 55.8 | element 2 |
| 4 | 12.89 | 14.82 | air | asphere |
| 5 | 26.261 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 11.536 | 5.58 | air |  |
| 7 | -18.464 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | 344.979 | 0.1 | air |  |
| 9 | 41.566 | 3.39 | 1.72047 / 34.7 | element 5 |
| 10 | -30.947 | d10 | air |  |
| 11 | -46.472 | 1.11 | 1.48749 / 70.2 | element 6 |
| 12 | -29.312 | 1.23 | air |  |
| 13 | 23.761 | 0.8 | 1.91082 / 35.3 | element 7 |
| 14 | 9.192 | 3.37 | 1.60342 / 38 | element 8 |
| 15 | -53.118 | 2.19 | air |  |
| 16 | infinity | 2.96 | air | stop |
| 17 | -115.956 | 0.8 | 1.83481 / 42.7 | element 9 |
| 18 | 9.582 | 3.45 | 1.64769 / 33.8 | element 10 |
| 19 | -187.956 | 0.15 | air |  |
| 20 | 16.818 | 4.37 | 1.497 / 81.5 | element 11 |
| 21 | -14.618 | d21 | air |  |
| 22 | -51.594 | 0.7 | 1.91082 / 35.3 | element 12 |
| 23 | 59.318 | d23 | air |  |
| 24 | 192.633 | 0.8 | 1.91082 / 35.3 | element 13 |
| 25 | 14.245 | 5.88 | 1.58313 / 59.4 | element 14 |
| 26 | -19.863 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.475949 | -3.82851E-05 | -7.50548E-08 | -2.946E-10 | 1.45343E-12 | -5.04519E-15 |
| 26 | 0 | 2.17541E-05 | -2.27082E-07 | 1.49496E-08 | -2.85254E-10 | 2.16561E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.35 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.92 deg, position 1 | 13.63 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.78 | mm | 0.0551 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.1 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 44.69 deg, position 2 | 13.63 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.84 | mm | 0.195 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.98 deg, position 3 | 13.63 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih_1` (calculated 13.1796): the printed height is that without distortion.
