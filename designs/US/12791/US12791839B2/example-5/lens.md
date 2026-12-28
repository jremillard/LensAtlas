# Camera lens, 6 elements, 26.5 mm, f/3.3

- lens: US12791839B2/example-5
- source: US12791839B2
- example: Numerical Example 5, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.5
- f_number: 3.3
- half_field_deg: 39.31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and apparatus including
optical system". It has 6 elements and 2 aspheric surfaces. The focal length is 26.5 mm at f/3.3,
with a half field of 39.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.308 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.769 | 0.84 | 2.001 / 29.1 | element 1 |
| 2 | 16.333 | 1.4 | air |  |
| 3 | infinity | 1.52 | air | stop |
| 4 | -13.66 | 0.5 | 1.69895 / 30.1 | element 2 |
| 5 | 15.694 | 2.86 | 1.7725 / 49.6 | element 3 |
| 6 | -19.634 | 1.31 | air |  |
| 7 | 41.421 | 4.39 | 2.001 / 29.1 | element 4 |
| 8 | -12.109 | 0.7 | 1.84666 / 23.8 | element 5 |
| 9 | -168.023 | 4.77 | air |  |
| 10 | -9.977 | 1.7 | 1.535 / 55.7 | element 6, asphere |
| 11 | -17.748 | 15.01 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | 1.61874E-04 | -3.94009E-07 |
| 11 | 0 | 2.2675E-04 | -6.64754E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.5 | mm | 0.106 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.01 | mm | 0.06 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.308 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
