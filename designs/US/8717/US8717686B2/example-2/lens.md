# Camera lens, 11 elements, 31.02 mm, f/1.85

- lens: US8717686B2/example-2
- source: US8717686B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.02
- f_number: 1.85
- half_field_deg: 35.53
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and optical
system manufacturing method". It has 11 elements and 2 aspheric surfaces. The focal length is 31.02
mm at f/1.85, with a half field of 35.53 degrees.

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
- Half field: 35.53 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.35 | 1.5 | 1.69679 / 55.52 | element 1 |
| 2 | 25.2423 | 4.9661 | air |  |
| 3 | 68.6565 | 1.5 | 1.5168 / 64.11 | element 2 |
| 4 | 28.1354 | 0.1 | 1.5205 / 50.97 | element 3 |
| 5 | 26.2816 | 11.5436 | air | asphere |
| 6 | 40.106 | 3.773 | 1.8348 / 42.72 | element 4 |
| 7 | 245.2122 | 1.3 | 1.51822 / 58.94 | element 5 |
| 8 | 55.0388 | 10.2521 | air |  |
| 9 | 35.8474 | 5.4498 | 1.75499 / 52.31 | element 6 |
| 10 | -90.5185 | 0.2911 | air |  |
| 11 | -1293.12 | 1.3203 | 1.51742 / 52.31 | element 7 |
| 12 | 59.5863 | 2.7402 | air |  |
| 13 | infinity | 10.97 | air | stop |
| 14 | -21.2472 | 1.402 | 1.78472 / 25.68 | element 8 |
| 15 | 62.9942 | 3.171 | 1.72915 / 54.66 | element 9 |
| 16 | -81.0024 | 2.1794 | air | asphere |
| 17 | -55.3719 | 3.3993 | 1.59319 / 67.9 | element 10 |
| 18 | -29.4567 | 0.1 | air |  |
| 19 | -608.4131 | 5.2751 | 1.804 / 46.58 | element 11 |
| 20 | -29.877 | 41.120063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.1286E-06 | -6.8248E-09 | 9.0137E-12 | -1.546E-14 |
| 16 | 0 | 1.8062E-05 | -5.8011E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.02 | mm | 0.124 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 41.12 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.53 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
