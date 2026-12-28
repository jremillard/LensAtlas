# Camera lens, 12 elements, 36.05 mm, f/1.85

- lens: US12386162B2/example-17
- source: US12386162B2
- example: Example 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.05
- f_number: 1.85
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 12 elements and 4 aspheric surfaces. The focal length is 36.05
mm at f/1.85, with a half field of 31.6 degrees.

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
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -500 | 2 | 1.5927 / 35.3 | element 1 |
| 2 | 27.30135 | 8.716 | air |  |
| 3 | 60.4632 | 3.84 | 1.94594 / 18 | element 2 |
| 4 | 220.11217 | 9.742 | air |  |
| 5 | -29.41908 | 1.659 | 1.77377 / 47.2 | element 3 |
| 6 | -33.35969 | 1.884 | air | asphere |
| 7 | 47.17368 | 10.592 | 1.76801 / 49.2 | element 4, asphere |
| 8 | -60.9701 | 0.2 | air |  |
| 9 | 27.06671 | 6.869 | 1.59319 / 67.9 | element 5 |
| 10 | -38.4061 | 1.5 | 1.69895 / 30.1 | element 6 |
| 11 | 22.53254 | 3.899 | air |  |
| 12 | infinity | 5.722 | air | stop |
| 13 | infinity | 2.7 | air |  |
| 14 | -20.48042 | 1.1 | 1.64769 / 33.7 | element 7 |
| 15 | -452.00052 | 0.648 | air |  |
| 16 | 80.79578 | 4.788 | 1.77377 / 47.2 | element 8, asphere |
| 17 | -31.41145 | 0.568 | air | asphere |
| 18 | -137.97943 | 6.4 | 1.49782 / 82.6 | element 9 |
| 19 | -21.82018 | 2.5 | air |  |
| 20 | -72.37319 | 4.704 | 1.94594 / 18 | element 10 |
| 21 | -25.72015 | 1.9 | 1.80518 / 25.4 | element 11 |
| 22 | -96.08935 | 2.66 | air |  |
| 23 | -34.82473 | 1.9 | 1.64769 / 33.7 | element 12 |
| 24 | infinity | 10.5 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.02986E-07 | 4.20882E-09 | -1.01963E-11 | 2.17897E-14 |
| 7 | 0 | -2.57635E-07 | 3.44388E-09 | -9.56027E-12 | 7.45193E-15 |
| 16 | 0 | -2.53184E-06 | 4.68537E-08 | -1.77268E-11 | -7.02284E-13 |
| 17 | 0 | 2.23902E-05 | 1.94868E-08 | 4.29642E-10 | -1.80787E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.05 | mm | 0.144 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.6 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from surface 24 |  | 13.1 | mm | 0.0524 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus, surface of
  the back focus.
- BF 13.1 is measured from surface 24, the flat rear face of the last lens; BFa is the same distance
  with the 1.6 filter taken in air.
