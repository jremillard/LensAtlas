# Camera lens, 15 elements, 22 mm, f/1.42

- lens: US11536934B2/example-8
- source: US11536934B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22
- f_number: 1.42
- half_field_deg: 44.52
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 15 elements and 3 aspheric surfaces. The focal length is 22 mm at f/1.42, with a
half field of 44.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.579 | 1.5 | 1.497 / 81.6 | element 1 |
| 2 | 23 | 12.46 | air |  |
| 3 | -662.124 | 1.8 | 1.437 / 95.1 | element 2 |
| 4 | 28.061 | 9.97 | air |  |
| 5 | -50.605 | 2 | 1.80809 / 22.8 | element 3 |
| 6 | 381.347 | 7.33 | 1.88202 / 37.2 | element 4 |
| 7 | -40.191 | 5 | air | asphere |
| 8 | 62.149 | 3.88 | 2.00069 / 25.5 | element 5 |
| 9 | 3570.991 | 2 | air |  |
| 10 | 100 | 10 | 1.437 / 95.1 | element 6 |
| 11 | -40 | 2 | 1.64769 / 33.8 | element 7 |
| 12 | 26.371 | 4 | air |  |
| 13 | 34.786 | 10 | 1.55032 / 75.5 | element 8 |
| 14 | -36.672 | 0 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 41.2 | 3 | 1.95906 / 17.5 | element 9 |
| 17 | 100 | 1.5 | 1.69369 / 23.7 | element 10 |
| 18 | 26.956 | 10.4 | air |  |
| 19 | 65.399 | 1.5 | 1.81328 / 19.9 | element 11 |
| 20 | 34.046 | 4.7 | 1.72916 / 54.7 | element 12 |
| 21 | -123.693 | 4.4 | air |  |
| 22 | 111.407 | 1.5 | 1.90366 / 31.3 | element 13 |
| 23 | 51.623 | 5.9 | 1.497 / 81.6 | element 14 |
| 24 | -61.553 | 6.18 | air |  |
| 25 | -60.532 | 1.5 | 1.497 / 81.6 | element 15, asphere |
| 26 | -2000 | 9 | air | asphere |
| 27 | infinity | 1.6 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 6.43021E-07 | 7.39214E-11 | -5.57224E-12 | 0 |
| 25 | 0 | -6.56028E-05 | 1.75805E-07 | 1.95029E-10 | -7.55772E-13 |
| 26 | 0 | -4.27544E-05 | 1.79627E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22 | mm | 0.088 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.06 | mm | 0.0442 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.52 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
