# Zoom lens, 13 elements, 4.65 to 52.085 mm, f/3.4 to 5.85

- lens: US8000025B2/table-23
- source: US8000025B2
- example: Table 23, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 52.085
- f_number: 3.4 to 5.85
- half_field_deg: 40.61 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 13 elements and 4 aspheric surfaces. The focal length is 4.65 to 52.085 mm at f/3.4 to 5.85,
with a half field of 40.61 to 4.23 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6499 | 3.40109 | 40.6107 | 0.3 | 18.9756 | 4.6225 | 3.0528 | 0.960643 |
| 2 | 14.9976 | 4.57355 | 14.418 | 9.4768 | 6.8855 | 4.0673 | 8.5565 | 0.944388 |
| 3 | 52.0854 | 5.84643 | 4.2309 | 18.9347 | 1 | 13.9922 | 4.473 | 0.870387 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9829 | 0.75 | 1.80518 / 25.5 | element 1 |
| 2 | 13.8878 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 13.8878 | 4.375 | 1.6655 / 55.3 | element 3 |
| 4 | infinity | d4 | air | asphere |
| 5 | 84.912 | 0.4 | 1.90366 / 31.3 | element 4 |
| 6 | 5.3932 | 3.2405 | air |  |
| 7 | -28.2219 | 0.4 | 1.62299 / 58.1 | element 5 |
| 8 | 9.7974 | 0.01 | 1.56732 / 42.8 | element 6 |
| 9 | 9.7974 | 2.1511 | 2.0017 / 20.6 | element 7 |
| 10 | 98.54 | d10 | air | asphere |
| 11 | infinity | 0.3 | air | stop |
| 12 | 4.6032 | 2.5082 | 1.48749 / 70.4 | element 8 |
| 13 | -27.4769 | 0.2 | air |  |
| 14 | 6.6056 | 1.7401 | 1.68398 / 31.2 | element 9, asphere |
| 15 | -15.5615 | 0.01 | 1.56732 / 42.8 | element 10 |
| 16 | -15.5615 | 0.4 | 2.00069 / 25.5 | element 11 |
| 17 | 4.8408 | 0.4 | air |  |
| 18 | 33.5738 | 0.8 | 1.62004 / 36.3 | element 12 |
| 19 | -45.8796 | d19 | air |  |
| 20 | 10.44 | 1.3051 | 1.51443 / 63.6 | element 13, asphere |
| 21 | 19.7182 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.44859E-06 | -3.16138E-09 | -4.46348E-11 | 1.30269E-13 |
| 10 | 0 | -1.36503E-04 | -7.12314E-07 | -3.65563E-08 | -2.35003E-09 |
| 14 | -1.18891 | -7.28073E-04 | -9.31333E-05 | 7.94547E-07 | -7.01384E-07 |
| 20 | 0 | -1.01241E-04 | 7.25117E-06 | -1.67079E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6499 | mm | 0.0186 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.96082 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.6107 deg, position 1 | 3.51 | mm | 0.0702 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 14.9976 | mm | 0.06 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.94475 | mm | 0.0075 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 52.0854 | mm | 0.208 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87062 | mm | 0.026 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
