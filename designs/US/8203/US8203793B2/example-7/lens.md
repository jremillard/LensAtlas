# Zoom lens, 13 elements, 18.39 to 28.67 mm, f/1.86 to 2.62

- lens: US8203793B2/example-7
- source: US8203793B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.39 to 28.67
- f_number: 1.86 to 2.62
- half_field_deg: 33.57 to 23.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 18.39 to 28.67
mm at f/1.86 to 2.62, with a half field of 33.57 to 23.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d18 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.39 | 1.86 | 33.57 | 34.3 | 34.18 | 0.7 | 9.19 | 0.65 | 0.25 |
| 2 | 22.31 | 2.18 | 28.67 | 25.09 | 29.51 | 7.66 | 10.36 | 6.39 | 0.24 |
| 3 | 28.67 | 2.62 | 23.05 | 16.16 | 20.8 | 18.36 | 8.27 | 15.41 | 0.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.21 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 23.917 | 5.42 | air |  |
| 3 | 44.241 | 1.75 | 1.6968 / 55.5 | element 2 |
| 4 | 26.817 | 7.28 | air |  |
| 5 | -482.036 | 1.8 | 1.65844 / 50.9 | element 3 |
| 6 | 57.214 | 1 | air |  |
| 7 | 71.177 | 3.6 | 1.52996 / 55.8 | element 4, asphere |
| 8 | 66.693 | d8 | air | asphere |
| 9 | 295.094 | 5.93 | 1.54814 / 45.8 | element 5 |
| 10 | -45.467 | 0.53 | air |  |
| 11 | 64.632 | 3.88 | 1.6727 / 32.1 | element 6 |
| 12 | -304.211 | 1.82 | air |  |
| 13 | -67.502 | 2.2 | 1.65844 / 50.9 | element 7 |
| 14 | -2511.881 | d14 | air |  |
| 15 | 88.829 | 2.58 | 1.56384 / 60.7 | element 8, stop |
| 16 | -74.024 | d16 | air |  |
| 17 | 30.089 | 1 | 2.105 / 17.2 | element 9 |
| 18 | 22.405 | d18 | air |  |
| 19 | -19.818 | 1.35 | 1.8 / 29.9 | element 10 |
| 20 | 92.804 | 7.6 | 1.497 / 81.5 | element 11 |
| 21 | -23.851 | 0.15 | air |  |
| 22 | 117.444 | 7.9 | 1.48749 / 70.2 | element 12 |
| 23 | -31.516 | d23 | air |  |
| 24 | 89.23 | 3.49 | 1.77071 / 23 | element 13 |
| 25 | -290.33 | 10.53 | air |  |
| 26 | infinity | 30.3 | 1.51633 / 64.1 |  |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 21 | 1.6968 / 55.5 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 1.95177E-05 | -4.0828E-08 | 7.94835E-11 | -1.06575E-13 | 0 |
| 8 | 0 | 1.14504E-05 | -4.08356E-08 | 5.43211E-11 | -2.98724E-14 | -9.67414E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.39 | mm | 0.0736 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.25 | mm | 0.0092 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.57 deg, position 1 | 12.2 | mm | 0.244 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 22.31 | mm | 0.0892 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.24 | mm | 0.0112 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.67 deg, position 2 | 12.2 | mm | 0.244 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 28.67 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.24 | mm | 0.0143 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.05 deg, position 3 | 12.2 | mm | 0.244 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
