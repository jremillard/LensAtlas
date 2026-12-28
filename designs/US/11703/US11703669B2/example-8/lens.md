# Zoom lens, 14 elements, 4.58 to 138.8 mm, f/2.06 to 4.64

- lens: US11703669B2/example-8
- source: US11703669B2
- example: Numerical Example 8, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.58 to 138.8
- f_number: 2.06 to 4.64
- half_field_deg: 35.77 to 1.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 4.58 to 138.8 mm at f/2.06 to 4.64, with a
half field of 35.77 to 1.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d17 | d24 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.58 | 2.06 | 35.77 | 0.73 | 34.66 | 8.97 | 2.46 |
| 2 | 35.8 | 4.06 | 5.27 | 32.95 | 5.35 | 6.31 | 14.02 |
| 3 | 138.8 | 4.64 | 1.36 | 44.1 | 1.45 | 17.7 | 1.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.384 | 2.01 | 1.90525 / 35 | element 1 |
| 2 | 60.403 | 7.14 | 1.497 / 81.5 | element 2 |
| 3 | -161.211 | 0.17 | air |  |
| 4 | 52.305 | 1.47 | 1.95834 / 17.5 | element 3 |
| 5 | 57.699 | 0.17 | air |  |
| 6 | 48.416 | 3.75 | 1.497 / 81.5 | element 4 |
| 7 | 412.161 | 0.17 | air |  |
| 8 | 34.013 | 1.34 | 1.88278 / 37.1 | element 5 |
| 9 | 26.858 | 0.17 | air |  |
| 10 | 27.36 | 3.88 | 1.497 / 81.5 | element 6 |
| 11 | 71.107 | d11 | air |  |
| 12 | 66.743 | 0.65 | 1.95375 / 32.3 | element 7, asphere |
| 13 | 7.581 | 4.85 | air |  |
| 14 | -12.167 | 0.6 | 1.70064 / 55.2 | element 8 |
| 15 | 33.078 | 0.2 | air |  |
| 16 | 23.698 | 2.16 | 1.96272 / 18.2 | element 9 |
| 17 | -48.167 | d17 | air |  |
| 18 | infinity | 1.52 | air | stop |
| 19 | 10.082 | 4.45 | 1.53775 / 74.7 | element 10, asphere |
| 20 | -58.411 | 1.06 | air | asphere |
| 21 | 27.948 | 2.68 | 1.88413 / 28.4 | element 11 |
| 22 | 9.049 | 0.49 | air |  |
| 23 | 14.345 | 1.72 | 1.55787 / 44.9 | element 12 |
| 24 | -317.043 | d24 | air |  |
| 25 | 18.212 | 4.5 | 1.55332 / 71.7 | element 13, asphere |
| 26 | -8.149 | 4.41 | 1.61314 / 37.2 | element 14 |
| 27 | -28.273 | d27 | air |  |
| 28 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 29 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A16 |
|---|---|---|---|---|---|
| 12 | 58.6609 | 6.11275E-06 | -4.40214E-07 | -3.30553E-09 | -1.00462E-16 |
| 19 | 0.0439581 | -8.18091E-05 | -7.72839E-08 | -4.17413E-09 | -1.03392E-15 |
| 20 | 42.6112 | 7.88559E-05 | 6.09073E-07 | 1.61937E-09 | -2.81668E-15 |
| 25 | 6.24758 | -1.29837E-04 | -6.26602E-07 | -5.42754E-08 | 2.97927E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.58 | mm | 0.0183 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.16 | mm | 0.0246 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.77 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 35.8 | mm | 0.143 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.71 | mm | 0.0708 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.27 deg, position 2 | 3.3 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 138.8 | mm | 0.555 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.12 | mm | 0.0694 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.36 deg, position 3 | 3.3 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.12544): the printed height is that without distortion.
