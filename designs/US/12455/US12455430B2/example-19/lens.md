# Camera lens, 12 elements, 36.05 mm, f/1.87

- lens: US12455430B2/example-19
- source: US12455430B2
- example: Example 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.05
- f_number: 1.87
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 12 elements and 4 aspheric surfaces. The focal length is 36.05
mm at f/1.87, with a half field of 31.2 degrees.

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
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -500 | 2 | 1.5927 / 35.3 | element 1 |
| 2 | 26.4474 | 11.431 | air |  |
| 3 | 54.58955 | 3.977 | 1.94594 / 18 | element 2 |
| 4 | 151.93034 | 2.197 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 10.067 | air |  |
| 7 | 40.90811 | 5.557 | 1.76801 / 49.2 | element 3, asphere |
| 8 | -104.02802 | 0.2 | air | asphere |
| 9 | 29.51647 | 6.609 | 1.59319 / 67.9 | element 4 |
| 10 | -42.76988 | 1.5 | 1.69895 / 30.1 | element 5 |
| 11 | 23.53316 | 6.21 | air |  |
| 12 | infinity | 4.594 | air | stop |
| 13 | infinity | 2.09 | 1.49782 / 82.6 | element 6 |
| 14 | -74.673 | 2.012 | air |  |
| 15 | -18.81061 | 1.1 | 1.64769 / 33.7 | element 7 |
| 16 | -248.50402 | 1.512 | air |  |
| 17 | 118.78898 | 4.866 | 1.77377 / 47.2 | element 8, asphere |
| 18 | -28.64501 | 0.2 | air | asphere |
| 19 | -125.10532 | 6.4 | 1.49782 / 82.6 | element 9 |
| 20 | -22.16547 | 2.5 | air |  |
| 21 | -66.18341 | 4.709 | 1.94594 / 18 | element 10 |
| 22 | -24.96921 | 1.9 | 1.80518 / 25.4 | element 11 |
| 23 | -199.98195 | 2.935 | air |  |
| 24 | -38.28094 | 1.9 | 1.64769 / 33.7 | element 12 |
| 25 | infinity | 10.5 | air |  |
| 26 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 3.16584E-07 | 2.6039E-09 | -1.78975E-11 | 5.41316E-14 |
| 8 | 0 | 4.344E-08 | -4.51994E-10 | -7.8008E-12 | 3.78367E-14 |
| 17 | 0 | -3.61366E-06 | 5.25325E-08 | -5.32628E-12 | 1.1702E-14 |
| 18 | 0 | 2.00858E-05 | 3.18374E-08 | 2.71615E-10 | -4.03272E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.05 | mm | 0.144 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.2 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.708 | mm | 0.0548 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
