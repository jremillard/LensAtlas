# Zoom lens, 17 elements, 16.48 to 117.7 mm, f/3.6 to 5.88

- lens: US8908284B2/embodiment-5
- source: US8908284B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 117.7
- f_number: 3.6 to 5.88
- half_field_deg: 39.65 to 6.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus equipped with
zoom lens". It has 17 elements and 2 aspheric surfaces. The focal length is 16.48 to 117.7 mm at
f/3.6 to 5.88, with a half field of 39.65 to 6.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d17 | d23 | d26 | d32 | d36 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.6 | 39.65 | 1.2 | 24.31 | 5.93 | 1.13 | 2.91 | 6.69 | 12.62 | 0.482979 |
| 2 | 52.2 | 5.3 | 14.67 | 23.82 | 6.42 | 5.77 | 1.3 | 5.55 | 4.05 | 32.05 | 0.471187 |
| 3 | 117.7 | 5.88 | 6.62 | 45.95 | 0.77 | 6.61 | 0.46 | 7.03 | 2.57 | 39.74 | 0.407835 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.261 | 2 | 1.8061 / 33.3 | element 1 |
| 2 | 45.157 | 7.22 | 1.497 / 81.5 | element 2 |
| 3 | 209.461 | 0.15 | air |  |
| 4 | 51.577 | 6.21 | 1.60311 / 60.6 | element 3 |
| 5 | 353.164 | d5 | air |  |
| 6 | 215.87 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 13.858 | 6.67 | air |  |
| 8 | -41.872 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 47.845 | 0.32 | air |  |
| 10 | 31.431 | 4.86 | 1.84666 / 23.8 | element 6 |
| 11 | -33.545 | 0.15 | air |  |
| 12 | -41.185 | 0.85 | 1.883 / 40.8 | element 7 |
| 13 | 226.151 | d13 | air |  |
| 14 | 49.049 | 1.49 | 1.83481 / 42.7 | element 8 |
| 15 | -179.433 | d15 | air |  |
| 16 | -57.49 | 0.8 | 1.8 / 29.8 | element 9 |
| 17 | 110.958 | d17 | air |  |
| 18 | 20.775 | 3.4 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -151.68 | 1.5 | air |  |
| 20 | infinity | 1.5 | air | stop |
| 21 | 19.671 | 0.9 | 1.84666 / 23.8 | element 11 |
| 22 | 12.986 | 4.35 | 1.48749 / 70.2 | element 12 |
| 23 | -55.87 | d23 | air |  |
| 24 | 131.2 | 0.7 | 1.90366 / 31.3 | element 13 |
| 25 | 11.155 | 2.15 | 1.84666 / 23.8 | element 14 |
| 26 | 29.632 | d26 | air |  |
| 27 | 20.432 | 2.98 | 1.57099 / 50.8 | element 15 |
| 28 | -106.631 | 1.44 | air |  |
| 29 | -18.761 | 3.42 | 1.68893 / 31.1 | element 16 |
| 30 | -12.469 | 0.93 | air |  |
| 31 | -10.856 | 1.4 | 1.85135 / 40.1 | element 17, asphere |
| 32 | -34.555 | d32 | air |  |
| 33 | infinity | 1.21 | 1.51633 / 64.1 |  |
| 34 | infinity | 1.1 | air |  |
| 35 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -2.38371E-05 | -1.55058E-08 | -8.26915E-12 | 0 |
| 31 | 0 | 5.74384E-06 | 1.3356E-08 | 4.2198E-09 | -5.89399E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.65 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 52.2 | mm | 0.209 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.67 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 117.7 | mm | 0.471 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.0588 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.62 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 12.3704): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.407835): printed BF 0.50 is nominal; the paraxial focus of
  the rounded tele data is 0.408.
