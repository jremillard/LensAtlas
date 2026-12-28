# Camera lens, 12 elements, 28.7 mm, f/1.85

- lens: US8717686B2/example-1
- source: US8717686B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.7
- f_number: 1.85
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and optical
system manufacturing method". It has 12 elements and 2 aspheric surfaces. The focal length is 28.7
mm at f/1.85, with a half field of 37.65 degrees.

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
- Half field: 37.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.1524 | 1.5 | 1.7725 / 49.61 | element 1 |
| 2 | 22.6487 | 6.3 | air |  |
| 3 | 64.7809 | 3.5 | 1.83481 / 42.73 | element 2 |
| 4 | 150 | 1.7 | 1.5168 / 63.88 | element 3 |
| 5 | 32.5 | 0.1 | 1.55389 / 38.23 | element 4 |
| 6 | 28.4668 | 15 | air | asphere |
| 7 | 41.4076 | 4.5 | 1.83481 / 42.73 | element 5 |
| 8 | -157.2545 | 1.4 | 1.51742 / 52.32 | element 6 |
| 9 | 39.7009 | 11.23 | air |  |
| 10 | 31.9258 | 5.8146 | 1.6968 / 55.52 | element 7 |
| 11 | -152.5356 | 3.9 | air |  |
| 12 | infinity | 0.9989 | air | stop |
| 13 | 89.3478 | 1.3 | 1.51742 / 52.2 | element 8 |
| 14 | 39.6652 | 5 | air |  |
| 15 | -26.3069 | 1.4 | 1.78472 / 25.64 | element 9 |
| 16 | 50.5684 | 3.5 | 1.59319 / 67.87 | element 10 |
| 17 | -98.4501 | 0.5 | air |  |
| 18 | 151.4501 | 3 | 1.7725 / 49.62 | element 11 |
| 19 | -89.8749 | 1.1 | air | asphere |
| 20 | -169.6497 | 4.5 | 1.804 / 46.6 | element 12 |
| 21 | -29.454 | 38.899672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.67675E-06 | -7.54681E-09 | -1.54602E-11 | -1.8389E-14 |
| 19 | 0 | 1.47607E-05 | -2.02245E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.7 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.9 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.65 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
