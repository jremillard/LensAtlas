# Camera lens, 20 elements, 10.3 mm, f/4.6

- lens: US8605362B2/example-1
- source: US8605362B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 4.6
- half_field_deg: 39.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method
for manufacturing zoom lens system". It has 20 elements and one aspheric surface. The focal length
is 10.3 mm at f/4.6, with a half field of 39.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.1356 | 1.8 | 1.85026 / 32.35 | element 1 |
| 2 | 36.0351 | 7 | 1.49782 / 82.51 | element 2 |
| 3 | 3038.1597 | 0.1 | air |  |
| 4 | 36.3362 | 5 | 1.729157 / 54.66 | element 3 |
| 5 | 170.0064 | 0.8 | air |  |
| 6 | 159.7676 | 1 | 1.816 / 46.62 | element 4, asphere |
| 7 | 11.1111 | 5.757 | air |  |
| 8 | -57.3031 | 0.8 | 1.816 / 46.62 | element 5 |
| 9 | 32.0791 | 0.202 | air |  |
| 10 | 18.8298 | 4 | 1.84666 / 23.78 | element 6 |
| 11 | -127.9381 | 0.317 | air |  |
| 12 | -90.0599 | 1 | 1.816 / 46.62 | element 7 |
| 13 | 41.7316 | 28.052 | air |  |
| 14 | 22.5107 | 0.8 | 1.834 / 37.16 | element 8 |
| 15 | 12.0861 | 2.5 | 1.603001 / 65.46 | element 9 |
| 16 | -69.171 | 1 | air |  |
| 17 | 864.1596 | 1 | 1.85026 / 32.35 | element 10 |
| 18 | 16.8557 | 2.2 | 1.603001 / 65.46 | element 11 |
| 19 | -47.4738 | 0.1 | air |  |
| 20 | 24.2921 | 1.8 | 1.729157 / 54.66 | element 12 |
| 21 | -67.1681 | 1 | air |  |
| 22 | infinity | 0.855 | air | stop |
| 23 | -43.6868 | 0.8 | 1.834807 / 42.72 | element 13 |
| 24 | 22.6901 | 0.8 | air |  |
| 25 | -25.0831 | 0.8 | 1.834807 / 42.72 | element 14 |
| 26 | 11.71 | 1.8 | 1.84666 / 23.78 | element 15 |
| 27 | -48.7106 | 16.081 | air |  |
| 28 | 24.1884 | 2.5 | 1.49782 / 82.51 | element 16 |
| 29 | -58.4609 | 0.2 | air |  |
| 30 | 40.9485 | 1 | 1.834807 / 42.72 | element 17 |
| 31 | 15.4156 | 3.5 | 1.49782 / 82.51 | element 18 |
| 32 | -46.0872 | 8.564 | air |  |
| 33 | 28.3973 | 2.5 | 1.49782 / 82.51 | element 19 |
| 34 | -123.1319 | 3.765 | air |  |
| 35 | -20.5259 | 1 | 1.84666 / 23.78 | element 20 |
| 36 | -54.7499 | 18.286681 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -21 | 4.26826E-06 | -9.97395E-09 | 1.52813E-11 | -3.70867E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.391 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.15 deg | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 18.2867). The patent means something else, or the number was misread.
