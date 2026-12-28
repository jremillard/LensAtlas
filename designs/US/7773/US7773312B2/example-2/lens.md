# Zoom lens, 7 elements, 4.3 to 18 mm, f/2.63 to 5.95

- lens: US7773312B2/example-2
- source: US7773312B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 18
- f_number: 2.63 to 5.95
- half_field_deg: 40.54 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 3 aspheric surfaces. The focal length is 4.3 to 18 mm at f/2.63 to
5.95, with a half field of 40.54 to 12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.3 | 2.63 | 40.54 | 12.34 | 2.16 | 5.1 |
| 2 | 10.74 | 4.2 | 19.84 | 3.32 | 11.62 | 3.7 |
| 3 | 18 | 5.95 | 12.15 | 0.83 | 20.89 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.181 | 1.5 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.41 | 2.16 | air | asphere |
| 3 | 7.925 | 1.7 | 1.94595 / 18 | element 2 |
| 4 | 12.422 | d4 | air |  |
| 5 | infinity | -0.53 | air | stop |
| 6 | 4.542 | 2.06 | 1.8061 / 40.9 | element 3, asphere |
| 7 | 99.999 | 0.6 | 1.69895 / 30.1 | element 4 |
| 8 | 4.065 | 0.6 | air |  |
| 9 | 14.868 | 0.6 | 1.76182 / 26.5 | element 5 |
| 10 | 4.879 | 2 | 1.63854 / 55.4 | element 6 |
| 11 | -9.583 | d11 | air |  |
| 12 | 35.415 | 1.4 | 1.63854 / 55.4 | element 7 |
| 13 | -41.083 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.71894 | -1.33587E-04 | 5.2719E-06 | -8.73981E-08 | 1.83065E-10 |
| 2 | -1.78837 | 1.54244E-03 | -2.9567E-05 | 2.38979E-06 | -6.77117E-08 |
| 6 | -0.509847 | -1.02684E-04 | 2.12167E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.54 deg, position 1 | 3.68 | mm | 0.0736 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.74 | mm | 0.043 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.84 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.15 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.38027), `ih_2` (calculated 3.79557): the printed height
  is that without distortion.
