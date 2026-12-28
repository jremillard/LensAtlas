# Camera lens, 15 elements, 51.5 mm, f/1.24

- lens: US10838201B2/data-1
- source: US10838201B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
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

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 15 elements and 4 aspheric surfaces. The focal length is 51.5 mm at f/1.24, with a half field
of 22.79 degrees.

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
| 1 | 82.909 | 8.39 | 1.76802 / 49.2 | element 1, asphere |
| 2 | -68.211 | 1.5 | 1.738 / 32.3 | element 2 |
| 3 | 77.682 | 0.2 | air |  |
| 4 | 40.481 | 6.87 | 1.95375 / 32.3 | element 3 |
| 5 | 855.015 | 0.2 | air |  |
| 6 | 74.822 | 1.4 | 1.65412 / 39.7 | element 4 |
| 7 | 25.21 | 6.56 | air |  |
| 8 | -1195.622 | 1.2 | 1.66565 / 35.6 | element 5 |
| 9 | 31.561 | 4.14 | 2.001 / 29.1 | element 6 |
| 10 | 75.602 | 3.47 | air |  |
| 11 | infinity | 3.09 | air | stop |
| 12 | -92.693 | 7.53 | 1.43875 / 94.7 | element 7 |
| 13 | -21.093 | 1.2 | 1.72047 / 34.7 | element 8 |
| 14 | 349.334 | 0.2 | air |  |
| 15 | 55.42 | 10.37 | 1.76385 / 48.5 | element 9 |
| 16 | -29.287 | 1.3 | 1.66565 / 35.6 | element 10 |
| 17 | 55.742 | 0.71 | air |  |
| 18 | 65.419 | 8.32 | 1.854 / 40.4 | element 11, asphere |
| 19 | -49.838 | 1 | air | asphere |
| 20 | 52.651 | 10.03 | 1.883 / 40.8 | element 12 |
| 21 | -47.216 | 1.5 | 1.66565 / 35.6 | element 13 |
| 22 | 41.182 | 7.53 | air |  |
| 23 | -48.251 | 1.4 | 1.6134 / 44.3 | element 14 |
| 24 | 151.332 | 3.9 | 1.854 / 40.4 | element 15 |
| 25 | -163.746 | 14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.39341E-06 | -4.81896E-10 | 7.22917E-14 | 2.22678E-17 | 0 |
| 18 | 0 | -2.25923E-06 | 8.73754E-10 | -3.92386E-12 | -8.48899E-18 | 0 |
| 19 | 0 | 1.43503E-06 | 8.01071E-10 | -1.43275E-12 | 0 | 0 |
| 25 | 0 | 2.90301E-06 | 2.73324E-10 | 1.09277E-11 | -1.31337E-14 | 5.68359E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14 | mm | 0.056 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.79 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
