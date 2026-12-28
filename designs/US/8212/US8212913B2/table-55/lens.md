# Zoom lens, 12 elements, 4.753 to 83.985 mm, f/2.92 to 5.12

- lens: US8212913B2/table-55
- source: US8212913B2
- example: Table 55, TABLE-US-00055 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 83.985
- f_number: 2.92 to 5.12
- half_field_deg: 38.57 to 2.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.753 to 83.985 mm at f/2.92 to
5.12, with a half field of 38.57 to 2.43 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7526 | 2.91908 | 38.5676 | 0.6 | 29.5571 | 6.7252 | 5.1844 | 0.876192 |
| 2 | 33.0026 | 3.31384 | 6.3193 | 23.7546 | 3.7147 | 3.1728 | 11.6686 | 0.871782 |
| 3 | 83.9848 | 5.1233 | 2.4326 | 28.3353 | 2.1 | 23.7256 | 3.0057 | 0.86888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.37395 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 30.08727 | 5.2646 | 1.497 / 81.6 | element 2 |
| 3 | 1248.31339 | 0.15 | air |  |
| 4 | 26.60463 | 3.536 | 1.76586 / 46.2 | element 3 |
| 5 | 58.56231 | d5 | air |  |
| 6 | 29.85248 | 0.7 | 2.0006 / 25.5 | element 4 |
| 7 | 8.29795 | 4.2721 | air |  |
| 8 | -25.68526 | 0.8 | 1.75605 / 47.8 | element 5, asphere |
| 9 | 14.5927 | 1.5988 | air | asphere |
| 10 | 16.76461 | 1.9427 | 1.94595 / 18 | element 6 |
| 11 | -103.02313 | 0.45 | 1.808 / 40.8 | element 7 |
| 12 | 77.76048 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 8.81557 | 1.6847 | 1.696 / 48.5 | element 8 |
| 15 | -551.81799 | 1.855 | air |  |
| 16 | 10.46051 | 2.1796 | 1.67502 / 56.6 | element 9, asphere |
| 17 | -8.55 | 0.45 | 1.74705 / 30.9 | element 10 |
| 18 | 6.49452 | d18 | air |  |
| 19 | 13.09103 | 2.5 | 1.51357 / 67.7 | element 11, asphere |
| 20 | -12.56166 | 0.45 | 1.82925 / 29.2 | element 12 |
| 21 | -22.44559 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 9.47607E-05 | -1.26149E-06 | 0 | 0 |
| 9 | 0 | 1.01574E-04 | -9.95207E-07 | 0 | 0 |
| 16 | 0 | -2.66627E-04 | -2.67386E-06 | -2.15463E-07 | 2.67509E-09 |
| 19 | 0 | -3.79416E-05 | 1.71788E-06 | -2.34932E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7526 | mm | 0.019 | printed | TABLE-US-00055 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8762 | mm | 0.006 | printed | TABLE-US-00055 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5676 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00055 or the text next to it |
| f_2 | focal length | position 2 | 33.0026 | mm | 0.132 | printed | TABLE-US-00055 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87195 | mm | 0.0165 | printed | TABLE-US-00055 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.3193 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00055 or the text next to it |
| f_3 | focal length | position 3 | 83.9848 | mm | 0.336 | printed | TABLE-US-00055 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.8701 | mm | 0.042 | printed | TABLE-US-00055 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4326 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00055 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
