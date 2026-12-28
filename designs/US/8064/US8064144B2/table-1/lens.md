# Zoom lens, 12 elements, 4.752 to 82.529 mm, f/2.92 to 4.35

- lens: US8064144B2/table-1
- source: US8064144B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.752 to 82.529
- f_number: 2.92 to 4.35
- half_field_deg: 38.55 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.752 to 82.529 mm at f/2.92 to
4.35, with a half field of 38.55 to 2.47 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7524 | 2.91648 | 38.5456 | 0.6 | 30.3658 | 6.426 | 5.5741 | 0.876408 |
| 2 | 33.0049 | 3.48271 | 6.2523 | 26.5565 | 3.5702 | 6.1225 | 11.9973 | 0.87177 |
| 3 | 82.529 | 4.34807 | 2.4721 | 33.9577 | 2.1 | 18.5502 | 3.4581 | 0.878598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.67874 | 1.15 | 2.2 / 24 | element 1 |
| 2 | 36.43543 | 5.0534 | 1.497 / 81.6 | element 2 |
| 3 | -416.24419 | 0.15 | air |  |
| 4 | 31.15733 | 3.5766 | 1.75161 / 48.6 | element 3 |
| 5 | 85.40205 | d5 | air |  |
| 6 | 41.03425 | 0.7 | 2 / 40 | element 4 |
| 7 | 7.60737 | 4.2999 | air |  |
| 8 | -19.89329 | 0.8 | 1.725 / 54 | element 5, asphere |
| 9 | 32.70363 | 0.9964 | air | asphere |
| 10 | 22.93899 | 1.674 | 2.2 / 24 | element 6 |
| 11 | -97.37342 | 0.45 | 1.79999 / 41.7 | element 7 |
| 12 | 111.71189 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 7.49994 | 1.9275 | 1.63645 / 59.1 | element 8 |
| 15 | 215.91767 | 1.6979 | air |  |
| 16 | 9.4319 | 1.9084 | 1.69652 / 42 | element 9, asphere |
| 17 | -11.33555 | 0.45 | 1.80595 / 30 | element 10 |
| 18 | 5.99424 | d18 | air |  |
| 19 | 12.22671 | 2.8 | 1.50044 / 69 | element 11, asphere |
| 20 | -14.83348 | 0.45 | 1.847 / 23.8 | element 12 |
| 21 | -22.64524 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.50052E-04 | -1.20811E-05 | 1.44741E-07 | -1.04598E-09 |
| 9 | 0 | 2.88194E-04 | -1.2052E-05 | 1.42732E-07 | -6.36269E-10 |
| 16 | 0 | -3.76392E-04 | -5.68479E-06 | -4.59085E-07 | 4.3796E-09 |
| 19 | 0 | -5.44658E-05 | 2.1243E-06 | -3.5519E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7524 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87587 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5456 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 33.0049 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87107 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 82.529 | mm | 0.33 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87851 | mm | 0.0413 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
