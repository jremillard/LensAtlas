# Camera lens, 7 elements, 12.4 mm, f/1.3

- lens: US12656573B2/example-2
- source: US12656573B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.4
- f_number: 1.3
- half_field_deg: 32.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "System and image capturing apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 12.4 mm at
f/1.3, with a half field of 32.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.635 | 1 | 1.6393 / 44.9 | element 1 |
| 2 | 99.154 | 0.39 | air |  |
| 3 | 13.334 | 3.34 | 1.85135 / 40.1 | element 2, asphere |
| 4 | -28.879 | 1.16 | air | asphere |
| 5 | infinity | -0.16 | air | stop |
| 6 | 18.082 | 2.64 | 1.834 / 37.2 | element 3 |
| 7 | -19.812 | 0.49 | 1.95906 / 17.5 | element 4 |
| 8 | 16.122 | 1.2 | air |  |
| 9 | 22.99 | 0.49 | 1.51742 / 52.4 | element 5 |
| 10 | 12.198 | 3.91 | 1.95375 / 32.3 | element 6 |
| 11 | -69.042 | 4.46 | air |  |
| 12 | 58.2 | 1.2 | 1.6356 / 23.9 | element 7, asphere |
| 13 | 10.051 | 0.79 | air | asphere |
| 14 | infinity | 1 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -9.4996E-05 | 8.85709E-08 | 8.38781E-09 | 0 | 0 |
| 4 | 0 | 5.89387E-05 | 2.33112E-08 | 1.02643E-08 | 0 | 0 |
| 12 | 0 | -4.66496E-03 | 1.73987E-04 | -7.91841E-06 | 2.13902E-07 | -2.31797E-09 |
| 13 | 0 | -3.43721E-03 | 1.12362E-04 | -2.98646E-06 | 4.53813E-08 | -2.87945E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.83 deg | 8 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 1.93592): rounding in the patent data; the table gives the
  printed BF to its image plane, the paraxial focus is about 0.01 mm short of it.
- **Doubtful value** `ih` (calculated 7.71147): the printed height is that without distortion.
