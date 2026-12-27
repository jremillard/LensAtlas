# Camera lens, 13 elements, 36.05 mm, f/1.86

- lens: US12386162B2/example-18
- source: US12386162B2
- example: Example 18, TABLE-US-00018 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.05
- f_number: 1.86
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 4 aspheric surfaces. The focal length is 36.05
mm at f/1.86, with a half field of 31.6 degrees.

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
| 2 | 31.30252 | 8.752 | air |  |
| 3 | 77.05411 | 4.224 | 1.94594 / 18 | element 2 |
| 4 | -4995.8734 | 12.332 | air |  |
| 5 | -34.14226 | 3.14 | 1.77377 / 47.2 | element 3 |
| 6 | -47.5911 | 0.1 | air | asphere |
| 7 | 41.6213 | 5.898 | 1.76801 / 49.2 | element 4, asphere |
| 8 | -65.35489 | 0.294 | air |  |
| 9 | 31.07689 | 6.046 | 1.59319 / 67.9 | element 5 |
| 10 | -44.14843 | 1.5 | 1.69895 / 30.1 | element 6 |
| 11 | 22.964 | 3.883 | air |  |
| 12 | infinity | 4.656 | air | stop |
| 13 | 95.03984 | 2.062 | 1.49782 / 82.6 | element 7 |
| 14 | -345.94097 | 2.289 | air |  |
| 15 | -19.00516 | 1.1 | 1.64769 / 33.7 | element 8 |
| 16 | -992.59484 | 1.622 | air |  |
| 17 | 123.45937 | 4.722 | 1.77377 / 47.2 | element 9, asphere |
| 18 | -28.92599 | 0.2 | air | asphere |
| 19 | -129.08817 | 6.4 | 1.49782 / 82.6 | element 10 |
| 20 | -21.31763 | 2.5 | air |  |
| 21 | -134.41671 | 5.154 | 1.94594 / 18 | element 11 |
| 22 | -26.15911 | 1.9 | 1.80518 / 25.4 | element 12 |
| 23 | 1225.1073 | 3.764 | air |  |
| 24 | -34.85007 | 1.9 | 1.64769 / 33.7 | element 13 |
| 25 | infinity | 10.5 | air |  |
| 26 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 9.02554E-07 | 3.14643E-09 | -1.89905E-12 | 1.77634E-14 |
| 7 | 0 | -1.81054E-07 | 2.54149E-09 | -7.43973E-12 | 8.48515E-15 |
| 17 | 0 | 3.23226E-06 | 4.85057E-08 | 1.3781E-11 | -1.32577E-13 |
| 18 | 0 | 2.32157E-05 | 3.57378E-08 | 3.07145E-10 | -6.42283E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.05 | mm | 0.144 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.1 | mm | 0.0524 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.6 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 13.7092). The patent means something else, or the number was misread.
