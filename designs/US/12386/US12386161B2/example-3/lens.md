# Camera lens, 15 elements, 99 mm, f/1.44

- lens: US12386161B2/example-3
- source: US12386161B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99
- f_number: 1.44
- half_field_deg: 12.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
having the same including five lens units of +−++− or +−−+− refractive powers". It has 15 elements
and 4 aspheric surfaces. The focal length is 99 mm at f/1.44, with a half field of 12.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.709 | 7.2 | 1.618 / 63.4 | element 1 |
| 2 | 369.488 | 0.2 | air |  |
| 3 | 69.023 | 7.29 | 1.497 / 81.5 | element 2 |
| 4 | 197.73 | 0.2 | air |  |
| 5 | 61.193 | 14.21 | 1.497 / 81.5 | element 3 |
| 6 | -127.175 | 2 | 1.8707 / 40.7 | element 4 |
| 7 | 93.34 | 0.21 | air |  |
| 8 | 95.976 | 5.85 | 1.497 / 81.5 | element 5 |
| 9 | 178.462 | 3.01 | air |  |
| 10 | 392.711 | 3.45 | 1.94594 / 18 | element 6 |
| 11 | -223.486 | 0.2 | air |  |
| 12 | 247.577 | 1.85 | 1.83481 / 42.7 | element 7 |
| 13 | 40.471 | 15.82 | air |  |
| 14 | infinity | 4.82 | air | stop |
| 15 | -63.837 | 1.4 | 1.72825 / 28.5 | element 8 |
| 16 | 44.3 | 9.51 | 1.8707 / 40.7 | element 9 |
| 17 | -74.293 | 6.91 | air |  |
| 18 | 43.005 | 4.33 | 1.72916 / 54.7 | element 10 |
| 19 | 141.112 | 1.4 | 1.69895 / 30.1 | element 11 |
| 20 | 66.919 | 2.02 | air |  |
| 21 | 114.498 | 8.3 | 1.7645 / 49.1 | element 12, asphere |
| 22 | -112.43 | 1 | air | asphere |
| 23 | 89.498 | 2.96 | 1.92286 / 20.9 | element 13 |
| 24 | 1396.785 | 1.2 | 1.673 / 38.3 | element 14 |
| 25 | 29.039 | 8.92 | air |  |
| 26 | -57.271 | 2 | 1.58313 / 59.4 | element 15, asphere |
| 27 | -140.719 | 17.24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 21 | 0 | -6.61737E-06 | -5.27557E-09 | -7.47702E-12 |
| 22 | 0 | -4.30497E-06 | -4.81815E-09 | -3.46829E-12 |
| 26 | 0 | -1.91464E-05 | 2.29584E-08 | -2.64435E-11 |
| 27 | 0 | -1.95897E-05 | 2.30203E-08 | -1.63145E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99 | mm | 0.396 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.24 | mm | 0.069 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.33 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.1061): the printed height is that without distortion.
