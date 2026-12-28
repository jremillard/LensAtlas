# Zoom lens, 13 elements, 3.912 to 79.999 mm, f/1.83 to 3.69

- lens: US7616386B2/example-7
- source: US7616386B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.912 to 79.999
- f_number: 1.83 to 3.69
- half_field_deg: 32.06 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-pickup apparatus". It has
13 elements and one aspheric surface. The focal length is 3.912 to 79.999 mm at f/1.83 to 3.69, with
a half field of 32.06 to 1.75 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 3.9122 | 1.83 | 32.06 | 0.5 | 27.76047 | 2.36314 | 10.92557 |
| 2 | 17.85 | 2.33 | 7.82 | 17.21963 | 11.04084 | 7.42124 | 5.86747 |
| 3 | 79.9994 | 3.69 | 1.75 | 27.03909 | 1.22138 | 2.14799 | 11.14072 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.3863 | 1.2 | 1.84666 / 29.4 | element 1 |
| 2 | 28.39763 | 0.12827 | air |  |
| 3 | 29.34852 | 3.5 | 1.83 / 59 | element 2 |
| 4 | 734.29207 | 0.15 | air |  |
| 5 | 25.76807 | 2.2 | 1.48749 / 70.2 | element 3 |
| 6 | 65.14833 | d6 | air |  |
| 7 | 30.53921 | 0.6 | 1.882997 / 40.8 | element 4 |
| 8 | 6.67815 | 2.15 | air |  |
| 9 | -9.34365 | 0.6 | 1.804 / 46.6 | element 5 |
| 10 | 16.16627 | 0.85 | air |  |
| 11 | 18.1712 | 1.8 | 1.808095 / 22.8 | element 6 |
| 12 | -33.66452 | d12 | air |  |
| 13 | infinity | 1.3 | air | stop |
| 14 | 59.09637 | 2.4 | 1.719995 / 50.2 | element 7 |
| 15 | -20.71318 | 0.2 | air |  |
| 16 | 25.37819 | 4.4 | 1.696797 / 55.5 | element 8 |
| 17 | -9.45301 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | -33.54028 | d18 | air |  |
| 19 | -12.36401 | 1.8 | 1.84666 / 23.9 | element 10 |
| 20 | -7.3688 | 0.6 | 1.603112 / 60.6 | element 11 |
| 21 | 19.13063 | d21 | air |  |
| 22 | 15.19297 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | 7.54403 | 6.8 | 1.583126 / 59.4 | element 13 |
| 24 | -9.23242 | 5 | air | asphere |
| 25 | infinity | 2 | 1.51633 / 64.1 |  |
| 26 | infinity | 2.60076 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | -1.26921 | 1.85516E-04 | -7.25684E-07 | -7.9018E-08 | 1.0194E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.9122 | mm | 0.0156 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.9197 | mm | 0.0357 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.06 deg, position 1 | 2.45 | mm | 0.049 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 17.85 | mm | 0.0714 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.9197 | mm | 0.0357 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.82 deg, position 2 | 2.45 | mm | 0.049 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 79.9994 | mm | 0.32 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.9197 | mm | 0.04 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.75 deg, position 3 | 2.45 | mm | 0.049 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.31449), `ih_2` (calculated 2.6025), `ih_3` (calculated
  2.6257): the printed height is that without distortion.
