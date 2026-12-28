# Camera lens, 11 elements, 18.58 mm, f/3.26

- lens: US9223119B2/example-2
- source: US9223119B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.58
- f_number: 3.26
- half_field_deg: 36.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 18.58 mm at f/3.26, with
a half field of 36.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | air |  |
| 2 | 32.389 | 1.6 | 1.91082 / 35.3 | element 1 |
| 3 | 15.821 | 7.22 | air |  |
| 4 | -8566.34 | 1.2 | 1.83481 / 42.7 | element 2 |
| 5 | 28.799 | 1 | air |  |
| 6 | 24.252 | 3.9 | 1.84666 / 23.9 | element 3 |
| 7 | 114.314 | 33.55 | air |  |
| 8 | 13.986 | 1.56 | 1.48749 / 70.2 | element 4 |
| 9 | 21.485 | 4 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 34.559 | 1.96 | 1.58313 / 59.4 | element 5, asphere |
| 12 | -234.073 | 1 | air | asphere |
| 13 | -62.991 | 1 | 1.84666 / 23.9 | element 6 |
| 14 | 20.007 | 4.26 | 1.72342 / 38 | element 7 |
| 15 | -19.37 | 5.3 | air |  |
| 16 | 129.521 | 1.59 | 1.92286 / 20.9 | element 8 |
| 17 | -37.438 | 1 | 1.72342 / 38 | element 9 |
| 18 | 17.445 | 3.84 | air |  |
| 19 | 19.603 | 4.4 | 1.6968 / 55.5 | element 10 |
| 20 | -23.252 | 1 | 1.60342 / 38 | element 11 |
| 21 | 18.262 | 20.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 1.05166 | -1.15232E-04 | -8.72019E-07 | -2.524E-08 | 1.76995E-10 | 7.57582E-13 |
| 12 | -3516.07 | -6.03318E-05 | -2.89476E-07 | -2.78464E-08 | 2.32353E-10 | 3.41924E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.58 | mm | 0.0743 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 20.94 | mm | 0.0838 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.32 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 12.3465): the printed height is that without distortion.
