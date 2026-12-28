# Camera lens, 14 elements, 51.6 mm, f/1.85

- lens: US12386162B2/example-4
- source: US12386162B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.85
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 14 elements and 2 aspheric surfaces. The focal length is 51.6
mm at f/1.85, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.34582 | 1.8 | 1.64769 / 33.7 | element 1 |
| 2 | 46.34338 | 4.852 | 1.94595 / 18 | element 2 |
| 3 | 88.17135 | 2.83 | air |  |
| 4 | -385.68443 | 6.805 | 1.755 / 52.3 | element 3 |
| 5 | -55.81519 | 0.1 | air |  |
| 6 | 32.37146 | 0.3 | 1.56093 / 36.6 | element 4, asphere |
| 7 | 34.7866 | 6.291 | 1.755 / 52.3 | element 5 |
| 8 | 3421.8081 | 0.2 | air |  |
| 9 | 34.21341 | 7.021 | 1.59319 / 67.9 | element 6 |
| 10 | -76.80721 | 1.5 | 1.64769 / 33.7 | element 7 |
| 11 | 20.90542 | 5.045 | air |  |
| 12 | infinity | 10.336 | air | stop |
| 13 | infinity | 2.7 | air |  |
| 14 | -23.99823 | 1.1 | 1.64769 / 33.7 | element 8 |
| 15 | 814.45031 | 0.2 | air |  |
| 16 | 93.44777 | 5.1 | 1.804 / 46.6 | element 9 |
| 17 | -40.16052 | 0.152 | 1.56093 / 36.6 | element 10 |
| 18 | -34.60672 | 3.204 | air | asphere |
| 19 | -128.30142 | 6.4 | 1.49782 / 82.6 | element 11 |
| 20 | -26.31276 | 2.5 | air |  |
| 21 | -78.26552 | 2.798 | 1.94595 / 18 | element 12 |
| 22 | -44.00653 | 2.232 | air |  |
| 23 | -46.73961 | 2 | 1.64769 / 33.7 | element 13 |
| 24 | -150.55235 | 2.958 | air |  |
| 25 | -40 | 1.9 | 1.64769 / 33.7 | element 14 |
| 26 | -179.87126 | 10.5 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 28 | infinity | 0.999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.82369E-06 | -1.73726E-09 | 2.00735E-12 | -4.327E-15 |
| 18 | 0 | 1.61711E-05 | 1.10899E-08 | 3.81964E-11 | -1.19949E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 13.099 | mm | 0.0524 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.0 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
