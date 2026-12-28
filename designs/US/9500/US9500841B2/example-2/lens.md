# Zoom lens, 8 elements, 5.06 to 19.72 mm, f/2.09 to 4.99

- lens: US9500841B2/example-2
- source: US9500841B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 19.72
- f_number: 2.09 to 4.99
- half_field_deg: 41.02 to 10.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 8 elements and 7 aspheric surfaces. The focal length is 5.06 to 19.72 mm at f/2.09
to 4.99, with a half field of 41.02 to 10.56 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 2.09 | 41.025 | 16.76 | 2.52 | 4.01 | 1.62 |
| 2 | 10 | 3.34 | 20.28 | 9.08 | 1.61 | 13.34 | 0.87 |
| 3 | 19.72 | 4.99 | 10.56 | 1 | 3.1 | 20.5 | 0.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.625 | 0.78 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 7.46 | 1.94 | air | asphere |
| 3 | infinity | 7.6 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 28.545 | 1.17 | 1.84666 / 23.78 | element 2 |
| 6 | 474.862 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 7.067 | 2.9 | 1.497 / 81.61 | element 3, asphere |
| 9 | -18.068 | 0.2 | air | asphere |
| 10 | 8.771 | 2.15 | 1.51633 / 64.14 | element 4 |
| 11 | -49.927 | 0.5 | 1.883 / 40.76 | element 5 |
| 12 | 5.618 | 0.53 | air |  |
| 13 | 7.627 | 2.02 | 1.497 / 81.61 | element 6 |
| 14 | -15.294 | d14 | air |  |
| 15 | 57.682 | 0.5 | 1.51633 / 64.14 | element 7, asphere |
| 16 | 6.077 | d16 | air | asphere |
| 17 | 83.078 | 1.65 | 1.6935 / 53.21 | element 8 |
| 18 | -9 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.698 | 3.7522E-05 | -3.48678E-08 | 0 |
| 2 | 0 | -4.9446E-04 | 1.05376E-06 | -9.30702E-08 |
| 8 | 0 | -2.19984E-04 | -4.6262E-06 | 7.25818E-08 |
| 9 | 0 | 3.39244E-04 | -5.25684E-06 | 1.69285E-07 |
| 15 | 0 | 5.90894E-04 | -6.84616E-05 | 4.50186E-06 |
| 16 | 0 | 5.46986E-04 | -8.32011E-05 | 5.56455E-06 |
| 18 | 0 | 1.5344E-03 | -2.32155E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.025 deg, position 1 | 3.78 | mm | 0.0756 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.28 deg, position 2 | 3.78 | mm | 0.0756 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.72 | mm | 0.0789 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.56 deg, position 3 | 3.78 | mm | 0.0756 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful values** `ih_1` (calculated 3.8587), `ih_2` (calculated 3.86064), `ih_3` (calculated
  3.85963): the printed height may be that of the image sensor, or a rounded field angle.
