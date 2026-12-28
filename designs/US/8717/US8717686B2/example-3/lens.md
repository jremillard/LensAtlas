# Camera lens, 10 elements, 28.7 mm, f/1.85

- lens: US8717686B2/example-3
- source: US8717686B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.7
- f_number: 1.85
- half_field_deg: 37.68
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and optical
system manufacturing method". It has 10 elements and 2 aspheric surfaces. The focal length is 28.7
mm at f/1.85, with a half field of 37.68 degrees.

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
- Half field: 37.68 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.3292 | 1.5 | 1.72915 / 54.66 | element 1 |
| 2 | 22.8109 | 5.5771 | air |  |
| 3 | 35.4413 | 1.5 | 1.5168 / 64.11 | element 2 |
| 4 | 23.481 | 0.2 | 1.5205 / 50.97 | element 3 |
| 5 | 21.5311 | 17 | air | asphere |
| 6 | 37.4414 | 3.3161 | 1.816 / 46.62 | element 4 |
| 7 | 104.2195 | 1.3 | 1.51822 / 58.94 | element 5 |
| 8 | 40.6864 | 10.8827 | air |  |
| 9 | 35.8877 | 5.2516 | 1.69679 / 55.52 | element 6 |
| 10 | -232.6661 | 5.9928 | air |  |
| 11 | infinity | 5.0287 | air | stop |
| 12 | 31.906 | 1.3 | 1.75519 / 27.51 | element 7 |
| 13 | 27.2893 | 5.6256 | air |  |
| 14 | -25.1103 | 1.4 | 1.78472 / 25.68 | element 8 |
| 15 | 30.2467 | 5.0249 | 1.80332 / 41.71 | element 9 |
| 16 | -69.5995 | 0.1 | air | asphere |
| 17 | 160.9651 | 5.4531 | 1.8061 / 40.94 | element 10 |
| 18 | -31.3476 | 38.900057 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.6948E-06 | -3.2588E-08 | 6.9827E-11 | -2.503E-13 |
| 16 | 0 | 1.278E-05 | 8.5592E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.7 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.9 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.68 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
