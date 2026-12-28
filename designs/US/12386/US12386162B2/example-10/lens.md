# Camera lens, 13 elements, 51.61 mm, f/1.85

- lens: US12386162B2/example-10
- source: US12386162B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.61
- f_number: 1.85
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 3 aspheric surfaces. The focal length is 51.61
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
| 1 | -47.4842 | 2 | 1.6727 / 32.2 | element 1 |
| 2 | 49.342 | 2.9 | 1.94595 / 18 | element 2 |
| 3 | 105.06869 | 2.85 | air |  |
| 4 | -214.61709 | 6.65 | 1.72916 / 54.6 | element 3 |
| 5 | -47.45376 | 0.64 | air |  |
| 6 | 36.92032 | 0.1 | 1.56093 / 36.6 | element 4, asphere |
| 7 | 37.08029 | 5.65 | 1.804 / 46.6 | element 5 |
| 8 | 227.67817 | 0.25 | air |  |
| 9 | 28.81243 | 7.4 | 1.59319 / 67.9 | element 6 |
| 10 | -141.32 | 1.5 | 1.64769 / 33.7 | element 7 |
| 11 | 21.19231 | 5.13 | air |  |
| 12 | infinity | 10.32 | air | stop |
| 13 | infinity | 2.7 | air |  |
| 14 | -23.47056 | 1.1 | 1.64769 / 33.7 | element 8 |
| 15 | 682.91466 | 0.2 | air |  |
| 16 | 83.29512 | 5 | 1.77377 / 47.2 | element 9, asphere |
| 17 | -35.02672 | 2.57 | air | asphere |
| 18 | -71.96528 | 6.4 | 1.49782 / 82.6 | element 10 |
| 19 | -23.20263 | 6.4 | air |  |
| 20 | -192.79576 | 2.95 | 1.94595 / 18 | element 11 |
| 21 | -65.623 | 2 | 1.64769 / 33.7 | element 12 |
| 22 | -664.5373 | 2.909 | air |  |
| 23 | -51.20031 | 1.9 | 1.64769 / 33.7 | element 13 |
| 24 | infinity | 10.5 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 26 | infinity | 1.011 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.82693E-07 | -2.32147E-10 | 1.82978E-12 | -1.19713E-15 |
| 16 | 0 | -2.77465E-07 | 1.84476E-08 | -7.60811E-11 | -2.05509E-13 |
| 17 | 0 | 1.46947E-05 | 2.13572E-08 | 8.25934E-11 | -6.58549E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.61 | mm | 0.206 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.0 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from surface 24 |  | 13.111 | mm | 0.0524 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus, surface of the back focus.
- BF 13.111 is measured from surface 24, the flat rear face of the last lens; BFa is the same
  distance with the 1.6 filter taken in air.
