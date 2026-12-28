# Camera lens, 14 elements, 51.6 mm, f/1.85

- lens: US12386162B2/example-2
- source: US12386162B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.85
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 14 elements and 2 aspheric surfaces. The focal length is 51.6
mm at f/1.85, with a half field of 22.8 degrees.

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
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.70605 | 1.8 | 1.738 / 32.3 | element 1 |
| 2 | 68.44172 | 3.469 | 1.92286 / 20.9 | element 2 |
| 3 | 740.5507 | 0.985 | air |  |
| 4 | -250.61896 | 4.504 | 1.59319 / 67.9 | element 3 |
| 5 | -42.16654 | 0.2 | air |  |
| 6 | 41.73745 | 0.103 | 1.56093 / 36.6 | element 4, asphere |
| 7 | 40.99975 | 5.408 | 1.83481 / 42.7 | element 5 |
| 8 | -316.20679 | 0.2 | air |  |
| 9 | 36.83151 | 7.628 | 1.49782 / 82.6 | element 6 |
| 10 | -47.01014 | 1.5 | 1.62004 / 36.4 | element 7 |
| 11 | 25.3813 | 4.386 | air |  |
| 12 | infinity | 10.848 | air | stop |
| 13 | infinity | 3 | air |  |
| 14 | -22.68035 | 1.1 | 1.64769 / 33.7 | element 8 |
| 15 | 219.0988 | 0.2 | air |  |
| 16 | 85.95366 | 4.848 | 1.83481 / 42.7 | element 9 |
| 17 | -48.7007 | 0.1 | 1.56093 / 36.6 | element 10 |
| 18 | -38.65718 | 2.196 | air | asphere |
| 19 | -133.55548 | 6.3 | 1.603 / 65.4 | element 11 |
| 20 | -26.81373 | 2.5 | air |  |
| 21 | -112.24414 | 2.782 | 1.90265 / 35.7 | element 12 |
| 22 | -53.62057 | 5.134 | air |  |
| 23 | -41.69274 | 2 | 1.53172 / 48.8 | element 13 |
| 24 | -133.37205 | 2.166 | air |  |
| 25 | -49.50596 | 2 | 1.60342 / 38 | element 14 |
| 26 | infinity | 10.5 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -8.44128E-07 | 9.38473E-10 | -2.90073E-12 | 6.84753E-15 |
| 18 | 0 | 1.66834E-05 | 1.07396E-08 | 3.36895E-11 | -1.25245E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.8 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from surface 26 |  | 13.1 | mm | 0.0524 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus, surface of the back focus.
- BF 13.1 is measured from surface 26, the flat rear face of the last lens; BFa is the same distance
  with the 1.6 filter taken in air.
