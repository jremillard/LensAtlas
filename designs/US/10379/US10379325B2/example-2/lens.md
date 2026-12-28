# Camera lens, 14 elements, 34.63 mm, f/1.45

- lens: US10379325B2/example-2
- source: US10379325B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.63
- f_number: 1.45
- half_field_deg: 31.99
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 34.63 mm at
f/1.45, with a half field of 31.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.155 | 2.3 | 1.58313 / 59.38 | element 1 |
| 2 | 26.439 | 13.17 | air | asphere |
| 3 | -70.966 | 2 | 1.48749 / 70.23 | element 2 |
| 4 | 82.436 | 2.5 | air |  |
| 5 | 907.063 | 7.56 | 2.001 / 29.13 | element 3 |
| 6 | -62.566 | 2.01 | air |  |
| 7 | -42.191 | 2.2 | 1.76182 / 26.52 | element 4 |
| 8 | 403.338 | 1.19 | air |  |
| 9 | 70.579 | 8.15 | 1.91082 / 35.25 | element 5 |
| 10 | -77.23 | 0.15 | air |  |
| 11 | 274.921 | 8.82 | 1.59522 / 67.74 | element 6 |
| 12 | -32.028 | 1.8 | 1.67542 / 34.82 | element 7 |
| 13 | -287.503 | 7.2 | air |  |
| 14 | 49.369 | 5.46 | 1.91082 / 35.25 | element 8 |
| 15 | -202.046 | 1.56 | air |  |
| 16 | -170.231 | 1.6 | 1.67542 / 34.82 | element 9 |
| 17 | 25.76 | 2.76 | 1.72916 / 54.68 | element 10 |
| 18 | 34.562 | 5.93 | air |  |
| 19 | infinity | 7.07 | air | stop |
| 20 | -21.926 | 3.32 | 1.497 / 81.54 | element 11 |
| 21 | -17.142 | 1.6 | 1.8 / 29.84 | element 12 |
| 22 | -70.57 | 0.15 | air |  |
| 23 | 111.677 | 7.23 | 1.59522 / 67.74 | element 13 |
| 24 | -30.044 | 0.15 | air |  |
| 25 | -152.673 | 5.22 | 1.85135 / 40.1 | element 14, asphere |
| 26 | -38.596 | 38.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.04435E-06 | -2.0631E-09 | 5.32852E-13 | -4.53635E-15 |
| 25 | 0 | -7.68375E-06 | -2.55253E-09 | 1.22839E-12 | -1.12763E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.63 | mm | 0.139 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.9 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.99 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.195): the printed height is that without distortion.
