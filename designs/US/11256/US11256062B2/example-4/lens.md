# Telephoto lens, 17 elements, 109.58 mm, f/2.92

- lens: US11256062B2/example-4
- source: US11256062B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 109.58
- f_number: 2.92
- half_field_deg: 11.17
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is 109.58 mm at f/2.92,
with a half field of 11.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.793 | 5.27 | 1.497 / 81.5 | element 1 |
| 2 | -312.91 | 0.15 | air |  |
| 3 | 57.058 | 5.24 | 1.76385 / 48.5 | element 2 |
| 4 | -864.124 | 1.6 | 1.85478 / 24.8 | element 3 |
| 5 | 64.788 | 0.14 | air |  |
| 6 | 44.013 | 5.52 | 1.4971 / 81.6 | element 4, asphere |
| 7 | -177.556 | 1.19 | air | asphere |
| 8 | 151.443 | 1.1 | 1.72916 / 54.7 | element 5 |
| 9 | 30.762 | 4.86 | air |  |
| 10 | -84.909 | 1.1 | 1.59349 / 67 | element 6 |
| 11 | 39.902 | 2.6 | 1.95906 / 17.5 | element 7 |
| 12 | 77.076 | 23.3 | air |  |
| 13 | infinity | 1.62 | air | stop |
| 14 | 233.437 | 1.93 | 1.43387 / 95.1 | element 8 |
| 15 | -1499.976 | 28.81 | air |  |
| 16 | 311.326 | 5.5 | 1.43875 / 94.7 | element 9 |
| 17 | -34.375 | 1.2 | 1.90043 / 37.4 | element 10 |
| 18 | -48.4 | 19.57 | air |  |
| 19 | 177.221 | 5.95 | 1.43387 / 95.1 | element 11 |
| 20 | -61.557 | 0 | air |  |
| 21 | 116.103 | 5.6 | 1.55032 / 75.5 | element 12 |
| 22 | -81.684 | 1 | 2.0509 / 26.9 | element 13 |
| 23 | -169.142 | 15.55 | air |  |
| 24 | -105.477 | 3.73 | 2.00069 / 25.5 | element 14 |
| 25 | -47.37 | 1.3 | 1.497 / 81.5 | element 15 |
| 26 | 151.951 | 4.32 | air |  |
| 27 | -42.369 | 1.5 | 1.72916 / 54.7 | element 16 |
| 28 | 111.159 | 0.15 | air |  |
| 29 | 48.618 | 4 | 1.43875 / 94.7 | element 17 |
| 30 | 90.968 | 21.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.55343E-07 | -5.08149E-10 | 1.5036E-12 | -5.65017E-15 |
| 7 | 0 | 2.62452E-06 | -1.41166E-09 | 6.43676E-13 | -2.18295E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 109.58 | mm | 0.438 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 21.2 | mm | 0.0848 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.17 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
