# Camera lens, 19 elements, 10.3 mm, f/4.7

- lens: US8605362B2/example-2
- source: US8605362B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 4.7
- half_field_deg: 39.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method
for manufacturing zoom lens system". It has 19 elements and one aspheric surface. The focal length
is 10.3 mm at f/4.7, with a half field of 39.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.1619 | 1.8 | 1.85026 / 32.35 | element 1 |
| 2 | 39.5859 | 8 | 1.49782 / 82.51 | element 2 |
| 3 | -284.0151 | 0.1 | air |  |
| 4 | 36.554 | 5 | 1.729157 / 54.66 | element 3 |
| 5 | 159.4459 | 0.8 | air |  |
| 6 | 127.6881 | 1 | 1.816 / 46.62 | element 4, asphere |
| 7 | 12.0348 | 5.06 | air |  |
| 8 | -49.9978 | 0.8 | 1.816 / 46.62 | element 5 |
| 9 | 29.2932 | 0.2 | air |  |
| 10 | 18.9882 | 4 | 1.84666 / 23.78 | element 6 |
| 11 | -37.9737 | 0.471 | air |  |
| 12 | -28.9543 | 1 | 1.834807 / 42.72 | element 7 |
| 13 | 48.3879 | 29.606 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 37.6996 | 0.8 | 1.834 / 37.16 | element 8 |
| 16 | 17.4219 | 2.5 | 1.59319 / 67.9 | element 9 |
| 17 | -25.8437 | 0.1 | air |  |
| 18 | 20.8989 | 2.5 | 1.518601 / 69.97 | element 10 |
| 19 | -16.6811 | 0.8 | 1.84666 / 23.78 | element 11 |
| 20 | -31.8438 | 0.855 | air |  |
| 21 | -36.491 | 0.8 | 1.834807 / 42.72 | element 12 |
| 22 | 29.3199 | 0.896 | air |  |
| 23 | -27.0631 | 0.8 | 1.834807 / 42.72 | element 13 |
| 24 | 18.2268 | 1.8 | 1.84666 / 23.78 | element 14 |
| 25 | -34.6409 | 18.465 | air |  |
| 26 | -50.1069 | 2 | 1.49782 / 82.51 | element 15 |
| 27 | -19.1363 | 0.2 | air |  |
| 28 | 96.2015 | 1 | 1.834807 / 42.72 | element 16 |
| 29 | 23.1567 | 4 | 1.49782 / 82.51 | element 17 |
| 30 | -46.1208 | 0.211 | air |  |
| 31 | 23.5512 | 3 | 1.49782 / 82.51 | element 18 |
| 32 | -152.9275 | 9.791 | air |  |
| 33 | -37.8588 | 1 | 1.84666 / 23.78 | element 19 |
| 34 | -283.7365 | 19.325297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 7.8617 | 1.8079E-07 | -6.06139E-09 | 4.62589E-11 | -2.2012E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 19.429 | mm | 0.0777 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.15 deg | 8 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 19.3253). The patent means something else, or the number was misread.
