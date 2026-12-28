# Camera lens, 14 elements, 83 mm, f/1.25

- lens: US12386161B2/example-2
- source: US12386161B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83
- f_number: 1.25
- half_field_deg: 14.61
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
having the same including five lens units of +−++− or +−−+− refractive powers". It has 14 elements
and 4 aspheric surfaces. The focal length is 83 mm at f/1.25, with a half field of 14.61 degrees.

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
- Half field: 14.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.91 | 7.6 | 1.76385 / 48.5 | element 1 |
| 2 | 278.185 | 0.2 | air |  |
| 3 | 81.251 | 4.11 | 1.59282 / 68.6 | element 2 |
| 4 | 137.891 | 0.83 | air |  |
| 5 | 75.102 | 13.89 | 1.497 / 81.5 | element 3 |
| 6 | -89.633 | 1.86 | 1.8919 / 37.1 | element 4 |
| 7 | 128.606 | 6.52 | air |  |
| 8 | -1506.651 | 4.06 | 1.94594 / 18 | element 5 |
| 9 | -117.758 | 0.2 | air |  |
| 10 | -19994.632 | 1.4 | 1.8061 / 33.3 | element 6 |
| 11 | 52.584 | 17.27 | air |  |
| 12 | infinity | 4.81 | air | stop |
| 13 | -83.985 | 1.4 | 1.69895 / 30.1 | element 7 |
| 14 | 47.79 | 10.25 | 1.8707 / 40.7 | element 8 |
| 15 | -110.778 | 5.29 | air |  |
| 16 | 41.915 | 8.74 | 1.6968 / 55.5 | element 9 |
| 17 | -173.265 | 1.4 | 1.69895 / 30.1 | element 10 |
| 18 | 89.247 | 1.05 | air |  |
| 19 | 88.271 | 8.63 | 1.85135 / 40.1 | element 11, asphere |
| 20 | -134.588 | 1 | air | asphere |
| 21 | 71.964 | 4.69 | 1.92286 / 20.9 | element 12 |
| 22 | -316.497 | 1.2 | 1.77047 / 29.7 | element 13 |
| 23 | 27.7 | 8.93 | air |  |
| 24 | -37.015 | 2 | 1.88202 / 37.2 | element 14, asphere |
| 25 | -58.504 | 15.69 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | -4.61083E-06 | -2.59781E-09 | -1.59591E-12 |
| 20 | 0 | -1.47775E-06 | -2.06115E-09 | -1.05938E-12 |
| 24 | 0 | 1.57806E-05 | -2.19149E-08 | 4.05207E-11 |
| 25 | 0 | 1.37873E-05 | -1.94341E-08 | 4.25441E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83 | mm | 0.332 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.69 | mm | 0.0628 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.61 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
