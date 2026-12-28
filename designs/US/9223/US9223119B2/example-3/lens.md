# Camera lens, 9 elements, 18.21 mm, f/3.6

- lens: US9223119B2/example-3
- source: US9223119B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.21
- f_number: 3.6
- half_field_deg: 36.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 18.21 mm at f/3.6, with a
half field of 36.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.413 | 1.3 | 1.72 / 50.2 | element 1 |
| 2 | 14.451 | 7.36 | air |  |
| 3 | -170.774 | 1 | 1.72 / 50.2 | element 2 |
| 4 | 38.022 | 0.1 | air |  |
| 5 | 21.514 | 2.27 | 1.92286 / 18.9 | element 3 |
| 6 | 31.158 | 32.36 | air |  |
| 7 | 30.945 | 2.67 | 1.7433 / 49.3 | element 4, asphere |
| 8 | 1744.885 | 2.8 | air |  |
| 9 | 19.076 | 0.8 | 1.84666 / 23.9 | element 5 |
| 10 | 11.515 | 4.1 | 1.60311 / 60.6 | element 6 |
| 11 | -51.101 | 1.8 | air |  |
| 12 | infinity | 2.03 | air | stop |
| 13 | -99.968 | 1.8 | 1.6779 / 54.9 | element 7, asphere |
| 14 | 21.571 | 13.76 | air |  |
| 15 | -47.215 | 1.2 | 1.58306 / 30.2 | element 8 |
| 16 | -46.684 | 0.27 | air | asphere |
| 17 | 21.961 | 2.4 | 1.58267 / 46.4 | element 9 |
| 18 | 50.717 | 18.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -8.20445E-06 | -4.85557E-08 | 1.1874E-10 | 0 |
| 13 | 0 | -3.29655E-06 | 3.35387E-07 | -7.73602E-10 | 0 |
| 16 | 0 | 3.39745E-05 | 2.25152E-07 | -1.22872E-09 | 7.03392E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.21 | mm | 0.0728 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.21 | mm | 0.0728 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.88 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 12.4566): the printed height is that without distortion.
