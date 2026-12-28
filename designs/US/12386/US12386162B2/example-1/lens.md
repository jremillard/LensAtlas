# Camera lens, 10 elements, 51.59 mm, f/1.85

- lens: US12386162B2/example-1
- source: US12386162B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.59
- f_number: 1.85
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 10 elements and 4 aspheric surfaces. The focal length is 51.59
mm at f/1.85, with a half field of 22.6 degrees.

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
- Half field: 22.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.21999 | 1.8 | 1.60342 / 38 | element 1 |
| 2 | -301.75553 | 2.422 | air |  |
| 3 | -50.10561 | 3.35 | 1.49782 / 82.6 | element 2 |
| 4 | -32.5731 | 0.2 | air |  |
| 5 | 45.59156 | 5.05 | 1.8208 / 42.7 | element 3, asphere |
| 6 | -214.20431 | 0.2 | air | asphere |
| 7 | 24.72595 | 7.194 | 1.59319 / 67.9 | element 4 |
| 8 | -5040.3805 | 0.1 | air |  |
| 9 | 1752.7868 | 1 | 1.60342 / 38 | element 5 |
| 10 | 18.45027 | 5.608 | air |  |
| 11 | infinity | 15.367 | air | stop |
| 12 | -23.43011 | 1 | 1.6727 / 32.2 | element 6 |
| 13 | -582.82234 | 0.2 | air |  |
| 14 | 127.87476 | 4.35 | 1.8208 / 42.7 | element 7, asphere |
| 15 | -43.94757 | 1.95 | air | asphere |
| 16 | -157.95993 | 5.6 | 1.603 / 65.4 | element 8 |
| 17 | -28.8515 | 3 | air |  |
| 18 | -374.08672 | 3.2 | 2.001 / 29.1 | element 9 |
| 19 | -68.25108 | 4.109 | air |  |
| 20 | -36.81307 | 1.5 | 1.69895 / 30.1 | element 10 |
| 21 | 177 | 11 | air |  |
| 22 | infinity | 1.6 | 1.5168 / 63.9 |  |
| 23 | infinity | 0.999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -1.10646E-06 | -5.14585E-10 |
| 6 | 0 | 3.82437E-07 | -2.48354E-10 |
| 14 | 0 | 2.59966E-06 | 2.7857E-09 |
| 15 | 0 | 9.97453E-06 | 1.00933E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.59 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 13.599 | mm | 0.0544 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.6 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
