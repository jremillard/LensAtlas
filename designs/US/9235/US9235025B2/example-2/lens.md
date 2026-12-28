# Camera lens, 12 elements, 35.88 mm, f/1.45

- lens: US9235025B2/example-2
- source: US9235025B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.88
- f_number: 1.45
- half_field_deg: 31.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Imaging optical system and image pickup
apparatus including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 35.88
mm at f/1.45, with a half field of 31.09 degrees.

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
- Half field: 31.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.189 | 2.5 | 1.72916 / 54.7 | element 1 |
| 2 | 35.993 | 9.16 | air |  |
| 3 | -196.245 | 4.4 | 1.84666 / 23.9 | element 2 |
| 4 | -61.179 | 10.52 | air |  |
| 5 | -30.643 | 1.9 | 1.80809 / 22.8 | element 3 |
| 6 | -402.16 | 0.2 | air |  |
| 7 | 136.859 | 6.8 | 1.854 / 40.4 | element 4, asphere |
| 8 | -48.859 | 0.2 | air |  |
| 9 | 109.645 | 5.82 | 1.72916 / 54.7 | element 5 |
| 10 | -51.807 | 0.9 | air |  |
| 11 | 187.717 | 2.4 | 1.80809 / 22.8 | element 6 |
| 12 | -185.275 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 40.799 | 13.91 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 73.09 | 5.24 | 1.83481 / 42.7 | element 8 |
| 16 | -60.391 | 1.3 | 1.51742 / 52.4 | element 9 |
| 17 | 29.107 | 7.48 | air |  |
| 18 | -23.041 | 1.5 | 1.80809 / 22.8 | element 10 |
| 19 | 154.263 | 6.01 | 1.883 / 40.8 | element 11 |
| 20 | -32.463 | 0.15 | air |  |
| 21 | 326.57 | 5.45 | 1.7725 / 49.6 | element 12 |
| 22 | -38.496 | 38.77 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -5.21875E-06 | 5.13741E-09 | -2.05161E-11 | 4.53067E-14 | -4.0228E-17 |
| 13 | 0 | 1.91423E-06 | 1.73656E-08 | -8.83548E-11 | 2.38442E-13 | -1.93864E-16 |
| 22 | 0 | 2.93084E-06 | -9.04798E-09 | 7.06725E-11 | -2.46566E-13 | 3.02917E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.88 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.77 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.09 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1316): the printed height is that without distortion.
