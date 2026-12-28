# Camera lens, 15 elements, 51.5 mm, f/1.24

- lens: US11256071B2/example-4
- source: US11256071B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 1.24
- half_field_deg: 22.79
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens apparatus and imaging system including
the same". It has 15 elements and 4 aspheric surfaces. The focal length is 51.5 mm at f/1.24, with a
half field of 22.79 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.892 | 12.42 | 1.76802 / 49.2 | element 1, asphere |
| 2 | -55.277 | 1 | 1.738 / 32.3 | element 2 |
| 3 | 76.505 | 2.38 | air |  |
| 4 | 41.265 | 5.51 | 1.95375 / 32.3 | element 3 |
| 5 | 419.045 | 0.67 | air |  |
| 6 | 85.376 | 1 | 1.65412 / 39.7 | element 4 |
| 7 | 23.769 | 6.53 | air |  |
| 8 | -86440.894 | 1 | 1.66565 / 35.6 | element 5 |
| 9 | 30.477 | 9.98 | 2.001 / 29.1 | element 6 |
| 10 | 97.639 | 3.47 | air |  |
| 11 | infinity | 3.09 | air | stop |
| 12 | 810.446 | 9.76 | 1.43875 / 94.7 | element 7 |
| 13 | -23.577 | 1.67 | 1.72047 / 34.7 | element 8 |
| 14 | 246.328 | 0.35 | air |  |
| 15 | 57.202 | 10.09 | 1.76385 / 48.5 | element 9 |
| 16 | -30.594 | 0.99 | 1.66565 / 35.6 | element 10 |
| 17 | 56.589 | 1.73 | air |  |
| 18 | 71.756 | 6.81 | 1.854 / 40.4 | element 11, asphere |
| 19 | -47.378 | 0.06 | air | asphere |
| 20 | 53.489 | 9.22 | 1.883 / 40.8 | element 12 |
| 21 | -44.512 | 1.98 | 1.66565 / 35.6 | element 13 |
| 22 | 34.871 | 9.28 | air |  |
| 23 | -40.641 | 1.96 | 1.6134 / 44.3 | element 14 |
| 24 | -2480.291 | 2.96 | 1.854 / 40.4 | element 15 |
| 25 | -154.75 | 9.96 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.25274E-06 | -4.1495E-10 | 9.58468E-14 | 2.22678E-17 | 0 |
| 18 | 0 | -2.25923E-06 | 8.73754E-10 | -3.92386E-12 | -8.48899E-18 | 0 |
| 19 | 0 | 1.43503E-06 | 8.01071E-10 | -1.43275E-12 | 0 | 0 |
| 25 | 0 | 2.90301E-06 | 2.73324E-10 | 1.09277E-11 | -1.31337E-14 | 5.68359E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9.96 | mm | 0.0398 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.79 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
