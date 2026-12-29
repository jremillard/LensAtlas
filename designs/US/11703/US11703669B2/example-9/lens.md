# Zoom lens, 14 elements, 4.72 to 141.72 mm, f/2.06 to 4.64

- lens: US11703669B2/example-9
- source: US11703669B2
- example: Numerical Example 9, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.72 to 141.72
- f_number: 2.06 to 4.64
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 4.72 to 141.72 mm at f/2.06 to 4.64, with a
half field of 34.9 degrees. The table gives 3 positions.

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
- Field: image heights up to 3.3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 | d22 | d24 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.72 | 2.06 | 34.9 | 0.55 | 37.44 | 13.1 | 9.16 | 4.53 | 1.003025 |
| 2 | 38.09 | 4.06 | not given | 29.85 | 8.15 | 1.98 | 10.87 | 13.93 | 0.996201 |
| 3 | 141.72 | 4.64 | not given | 37.17 | 0.82 | 0.49 | 22.61 | 3.69 | 1.028712 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.151 | 1.76 | 1.96752 / 31.2 | element 1 |
| 2 | 54.619 | 7.14 | 1.47736 / 80.9 | element 2 |
| 3 | -223.893 | 0.17 | air |  |
| 4 | 59.107 | 1.27 | 1.963 / 18.2 | element 3 |
| 5 | 70.632 | 0.17 | air |  |
| 6 | 56.397 | 3.79 | 1.56395 / 72.1 | element 4 |
| 7 | 575.677 | 0.17 | air |  |
| 8 | 32.329 | 1.01 | 1.86095 / 28.1 | element 5 |
| 9 | 28.136 | 0.17 | air |  |
| 10 | 28.424 | 4.98 | 1.43421 / 95.1 | element 6 |
| 11 | 108.699 | d11 | air |  |
| 12 | 58.429 | 0.52 | 1.95375 / 32.3 | element 7, asphere |
| 13 | 7.49 | 4.93 | air |  |
| 14 | -12.352 | 0.69 | 1.69666 / 55.5 | element 8 |
| 15 | 28.192 | 0.17 | air |  |
| 16 | 20.971 | 2.42 | 1.95443 / 17.9 | element 9 |
| 17 | -60.028 | d17 | air |  |
| 18 | infinity | 1.32 | air | stop |
| 19 | 10.539 | 3.24 | 1.53775 / 74.7 | element 10, asphere |
| 20 | -52.941 | 1.69 | air | asphere |
| 21 | 22.809 | 1.62 | 1.89004 / 31.7 | element 11 |
| 22 | 9.613 | d22 | air |  |
| 23 | 20.243 | 3.66 | 1.59515 / 67.4 | element 12 |
| 24 | -172.843 | d24 | air |  |
| 25 | 17.87 | 4.51 | 1.55332 / 71.7 | element 13, asphere |
| 26 | -8.248 | 4.52 | 1.7282 / 36.2 | element 14 |
| 27 | -26.364 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A16 |
|---|---|---|---|---|---|
| 12 | 42.7341 | -5.96989E-06 | -4.15753E-07 | -3.30553E-09 | -7.36108E-17 |
| 19 | 0.0998217 | -9.80035E-05 | -4.79424E-07 | -4.17413E-09 | -1.11387E-15 |
| 20 | 35.0628 | 4.72596E-05 | 2.30156E-07 | 1.61937E-09 | -8.86808E-16 |
| 25 | 6.94502 | -1.14919E-04 | -1.20721E-06 | -5.42754E-08 | -2.10388E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.72 | mm | 0.0189 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.19 | mm | 0.0248 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.9 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 38.09 | mm | 0.152 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.59 | mm | 0.0624 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 141.72 | mm | 0.567 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.35 | mm | 0.0709 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 3.3 mm at position 2: no field angle is given for it.
- Image height 3.3 mm at position 3: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- The printed half angles of the middle and telephoto positions (34.9°, 51.33°) cannot be right and
  are left out.
- **Doubtful value** `ih_1` (calculated 3.122): the printed height is that without distortion.
- Field: the patent prints this height for every position.
