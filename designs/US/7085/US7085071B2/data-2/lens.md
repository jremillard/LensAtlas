# Zoom lens, 9 elements, 5.001 to 14.6 mm, f/2.83 to 3.99

- lens: US7085071B2/data-2
- source: US7085071B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.001 to 14.6
- f_number: 2.83 to 3.99
- half_field_deg: 32.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 9 elements and 5 aspheric
surfaces. The focal length is 5.001 to 14.6 mm at f/2.83 to 3.99, with a half field of 32.6 to 11.6
degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d15 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.00105 | 2.8257 | 32.6 | 0.99857 | 7.15056 | 5.89443 | 0.09997 | 1.09996 | 3.44559 |
| 2 | 8.70106 | 3.6392 | 19.4 | 3.65006 | 4.49602 | 2.01648 | 3.14699 | 2.13853 | 3.23816 |
| 3 | 14.59966 | 3.9902 | 11.6 | 6.94968 | 1.19946 | 0.9996 | 4.80819 | 3.23284 | 1.49935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.7597 | 11.4997 | 1.68893 / 31.07 | element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 8.2086 | 3.3 | 1.618 / 63.33 | element 2, asphere |
| 4 | -49.7588 | d4 | air |  |
| 5 | -11.368 | 0.9 | 1.7432 / 49.34 | element 3, asphere |
| 6 | 4.3173 | 1.5983 | air | asphere |
| 7 | 10.2292 | 1.3 | 1.71736 / 29.52 | element 4 |
| 8 | -32.6994 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 4.7862 | 3.1647 | 1.7432 / 49.34 | element 5, asphere |
| 11 | 20 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 4.1429 | 1 | air |  |
| 13 | 56.6663 | 1.4 | 1.6935 / 53.21 | element 7 |
| 14 | -12.7945 | d14 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 7.8917 | 3 | 1.60311 / 60.64 | element 8 |
| 17 | -20 | 0.7 | 1.84666 / 23.78 | element 9 |
| 18 | 304.7498 | d18 | air |  |
| 19 | infinity | 1.05 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.6062E-04 | -2.8033E-06 | 1.5008E-08 |
| 3 | 0 | -3.7455E-04 | -7.5607E-07 | -3.3775E-08 |
| 5 | 0 | 6.1124E-04 | 8.96E-06 | -1.0452E-06 |
| 6 | 0 | -1.6183E-03 | 4.0365E-05 | -9.1482E-06 |
| 10 | 0 | -4.5256E-04 | -1.2357E-05 | -9.2827E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00105 | mm | 0.02 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.6 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.70106 | mm | 0.0348 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.4 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 14.59966 | mm | 0.0584 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
