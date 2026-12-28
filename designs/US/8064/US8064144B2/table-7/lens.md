# Zoom lens, 12 elements, 4.753 to 82.525 mm, f/2.92 to 4.67

- lens: US8064144B2/table-7
- source: US8064144B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 82.525
- f_number: 2.92 to 4.67
- half_field_deg: 38.58 to 2.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.753 to 82.525 mm at f/2.92 to
4.67, with a half field of 38.58 to 2.48 degrees. The table gives 3 positions.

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
| 1 | 4.7532 | 2.91537 | 38.5791 | 0.6 | 30.3595 | 6.9274 | 5.6506 | 0.881066 |
| 2 | 33.0062 | 3.36011 | 6.3085 | 25.8935 | 3.6537 | 4.6762 | 11.658 | 0.877802 |
| 3 | 82.525 | 4.67079 | 2.4788 | 31.8378 | 2.1 | 21.2415 | 3.4581 | 0.90556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.40168 | 1.15 | 2.2 / 24 | element 1 |
| 2 | 32.7321 | 4.6056 | 1.497 / 81.6 | element 2 |
| 3 | 1811.82817 | 0.15 | air |  |
| 4 | 29.28012 | 3.2545 | 1.77209 / 45.3 | element 3 |
| 5 | 73.51295 | d5 | air |  |
| 6 | 23.77851 | 0.7 | 2.2 / 24 | element 4 |
| 7 | 9.42084 | 4.4 | air |  |
| 8 | -22.78173 | 0.8 | 1.725 / 54 | element 5 |
| 9 | 13.93477 | 1.725 | air |  |
| 10 | 16.62157 | 2.1499 | 1.92286 / 20.9 | element 6, asphere |
| 11 | -62.38542 | 0.45 | 1.725 / 54 | element 7 |
| 12 | 60.02022 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 8.88082 | 1.6568 | 1.81328 / 37.1 | element 8 |
| 15 | 227.60274 | 0.9343 | air |  |
| 16 | 9.98408 | 2.1364 | 1.73182 / 52.5 | element 9, asphere |
| 17 | -10.72168 | 0.45 | 1.82217 / 27.4 | element 10 |
| 18 | 5.7729 | d18 | air |  |
| 19 | 12.46093 | 2.5 | 1.4919 / 69.9 | element 11, asphere |
| 20 | -13.24787 | 0.45 | 1.847 / 23.8 | element 12 |
| 21 | -20.44955 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.14154E-05 | -3.77234E-07 | 4.7417E-09 | -4.4372E-11 |
| 16 | 0 | -1.9135E-04 | -2.30283E-06 | -1.2314E-07 | 2.392E-09 |
| 19 | 0 | -6.46229E-05 | 1.80827E-06 | -2.76706E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7532 | mm | 0.019 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88092 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5791 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 33.0062 | mm | 0.132 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87773 | mm | 0.0165 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 82.525 | mm | 0.33 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.9055 | mm | 0.0413 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
