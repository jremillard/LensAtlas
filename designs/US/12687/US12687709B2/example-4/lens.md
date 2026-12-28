# Camera lens, 16 elements, 91.8 mm, f/2.85

- lens: US12687709B2/example-4
- source: US12687709B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 91.8
- f_number: 2.85
- half_field_deg: 13.43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements and 2 aspheric surfaces. The focal length is
91.8 mm at f/2.85, with a half field of 13.43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.43 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 408.2969 | 3.38 | 1.83481 / 42.73 | element 1 |
| 2 | -272.198 | 0.2 | air |  |
| 3 | 88.8401 | 1.2 | 1.85451 / 25.15 | element 2 |
| 4 | 40.6806 | 7.283 | 1.59319 / 67.9 | element 3 |
| 5 | -2294.7045 | 0.2 | air |  |
| 6 | 44.6204 | 4.666 | 1.59319 / 67.9 | element 4, asphere |
| 7 | 181.6868 | 2.004 | air |  |
| 8 | -474.3707 | 1.1 | 1.5186 / 69.89 | element 5 |
| 9 | 37.2782 | 2.943 | air |  |
| 10 | 257.8909 | 1.1 | 1.72047 / 34.71 | element 6 |
| 11 | 35.7865 | 2.739 | 1.94594 / 17.98 | element 7 |
| 12 | 67.2338 | 22.744 | air |  |
| 13 | infinity | 23.943 | air | stop |
| 14 | 80.296 | 2.599 | 1.85225 / 41.93 | element 8 |
| 15 | -261.2143 | 0.2 | air |  |
| 16 | 103.5562 | 1.127 | 1.85451 / 25.15 | element 9 |
| 17 | 33.2058 | 5.48 | 1.59319 / 67.9 | element 10 |
| 18 | -115.1949 | 2.371 | air |  |
| 19 | -489.7555 | 1.182 | 1.90412 / 28.78 | element 11 |
| 20 | 84.0357 | 2 | air |  |
| 21 | 1584.8325 | 1.1 | 1.5186 / 69.89 | element 12 |
| 22 | 30.4557 | 3.319 | 1.94594 / 17.98 | element 13 |
| 23 | 42.4678 | 3 | air |  |
| 24 | 50.1735 | 1.1 | 2.00069 / 25.46 | element 14 |
| 25 | 29.4301 | 7.673 | 1.81892 / 43.48 | element 15 |
| 26 | -234.4595 | 24.209 | air |  |
| 27 | -20.3038 | 1.5 | 1.5168 / 64.13 | element 16, asphere |
| 28 | -38.3517 | 13.941924 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.39939E-07 | -9.81797E-11 | -3.74424E-13 | 1.22198E-15 | -1.9326E-18 |
| 27 | 0 | 1.58902E-05 | 1.67973E-08 | 2.63185E-11 | -9.61351E-14 | 5.6942E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 91.8 | mm | 0.367 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.94 | mm | 0.0558 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.43 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
