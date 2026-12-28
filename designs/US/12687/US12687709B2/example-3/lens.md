# Telephoto lens, 16 elements, 112.7 mm, f/2.92

- lens: US12687709B2/example-3
- source: US12687709B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 112.7
- f_number: 2.92
- half_field_deg: 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system". It has 16 elements and 2 aspheric surfaces. The focal length
is 112.7 mm at f/2.92, with a half field of 10.9 degrees.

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
- Half field: 10.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 355.1676 | 3.588 | 1.83327 / 42.78 | element 1 |
| 2 | -285.0651 | 4.067 | air |  |
| 3 | 69.2281 | 2.242 | 1.85451 / 25.15 | element 2 |
| 4 | 35.8609 | 7.035 | 1.59319 / 67.9 | element 3 |
| 5 | 290.9476 | 0.2 | air |  |
| 6 | 51.7012 | 5.811 | 1.59319 / 67.9 | element 4, asphere |
| 7 | 490.4661 | 2.233 | air |  |
| 8 | -343.8397 | 1.159 | 1.5186 / 69.89 | element 5 |
| 9 | 43.0965 | 5.534 | air |  |
| 10 | 235.9802 | 1.189 | 1.72047 / 34.71 | element 6 |
| 11 | 32.9473 | 2.618 | 1.94594 / 17.98 | element 7 |
| 12 | 56.6601 | 23.545 | air |  |
| 13 | infinity | 22.608 | air | stop |
| 14 | 126.3547 | 2.4 | 1.83369 / 42.76 | element 8 |
| 15 | -603.5933 | 0.22 | air |  |
| 16 | 69.9801 | 1.1 | 1.85451 / 25.15 | element 9 |
| 17 | 34.331 | 5.8 | 1.59319 / 67.9 | element 10 |
| 18 | -90.9674 | 3.338 | air |  |
| 19 | 219.3497 | 1.198 | 1.9418 / 30.88 | element 11 |
| 20 | 48.5362 | 2 | air |  |
| 21 | 113.6761 | 1.2 | 1.5186 / 69.89 | element 12 |
| 22 | 26.146 | 3.256 | 1.94594 / 17.98 | element 13 |
| 23 | 34.4512 | 3 | air |  |
| 24 | 38.6884 | 1.1 | 2.00069 / 25.46 | element 14 |
| 25 | 23.5045 | 7.441 | 1.8061 / 40.97 | element 15 |
| 26 | 293.6016 | 19.2 | air |  |
| 27 | -20.7242 | 2.129 | 1.5168 / 64.13 | element 16, asphere |
| 28 | -33.3932 | 18.233138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -7.80076E-08 | 7.83037E-11 | -1.44363E-13 | 0 | 0 |
| 27 | 0 | 1.27301E-05 | 1.49611E-08 | 9.59928E-12 | -4.03456E-15 | 3.2657E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 112.7 | mm | 0.451 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.23 | mm | 0.0729 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.9 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
