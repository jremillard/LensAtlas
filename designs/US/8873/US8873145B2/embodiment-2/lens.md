# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8873145B2/embodiment-2
- source: US8873145B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.61 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 10 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.61 to 14.8 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.49 | 3.64041 | 40.6124 | 15.8219 | 1.6 | 6.2586 | 14.198602 |
| 2 | 24.234 | 5.30464 | 24.4707 | 6.3969 | 5.8472 | 7.6892 | 14.198318 |
| 3 | 40.5302 | 5.82469 | 14.7977 | 0.6 | 12.8389 | 9.1453 | 14.197158 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.871 | 0.8 | 1.88202 / 37.2 | element 1, asphere |
| 2 | 10.32 | 5.4431 | air | asphere |
| 3 | -14.5347 | 0.5 | 1.59282 / 68.6 | element 2 |
| 4 | -1000 | 0.2 | air |  |
| 5 | 19.1049 | 1.0601 | 2.10205 / 16.8 | element 3, asphere |
| 6 | 28.5665 | d6 | air | asphere |
| 7 | 12.3047 | 2.0148 | 1.772 / 50 | element 4, asphere |
| 8 | -188.8744 | 1 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 23.0818 | 0.4 | 1.90366 / 31.3 | element 5 |
| 11 | 7.4595 | 3.3931 | 1.497 / 81.6 | element 6 |
| 12 | -21.5566 | 1.6531 | air |  |
| 13 | 41.5142 | 1.2 | 1.56732 / 42.8 | element 7 |
| 14 | -564.851 | d14 | air |  |
| 15 | -1000 | 0.4 | 1.772 / 50 | element 8, asphere |
| 16 | 11.5233 | d16 | air | asphere |
| 17 | 51.1577 | 3.3251 | 1.772 / 50 | element 9, asphere |
| 18 | -46.0452 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 4.35811E-06 | -5.52493E-08 | 3.15012E-10 |
| 2 | 0 | -4.4687E-05 | 5.37477E-06 | -2.72054E-08 | 1.52878E-10 |
| 5 | 0 | -1E-04 | -1.81378E-06 | 7.03168E-08 | -1.82495E-09 |
| 6 | 0 | -6.98193E-05 | -1.9364E-06 | 5.7974E-08 | -1.54384E-09 |
| 7 | 0 | -3.81351E-05 | 8.7863E-07 | -5.38957E-08 | 6.11761E-10 |
| 8 | 0 | 6.14458E-05 | 6.74718E-07 | -5.59248E-08 | 6.79213E-10 |
| 15 | 0 | 0 | 9.96846E-06 | -8.92578E-07 | 2.07491E-08 |
| 16 | 0 | 1.80305E-05 | 9.84405E-06 | -9.28332E-07 | 2.06115E-08 |
| 17 | 0 | -9.02464E-07 | 5.70296E-07 | -3.43737E-09 | -2.9893E-11 |
| 18 | 0 | -2.34004E-05 | 2.58266E-07 | 2.77198E-09 | -6.07224E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.49 | mm | 0.058 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.6124 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 40.5302 | mm | 0.162 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
