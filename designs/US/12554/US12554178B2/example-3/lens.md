# Telephoto lens, 17 elements, 193.86 mm, f/2.88

- lens: US12554178B2/example-3
- source: US12554178B2
- example: Numerical Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 193.86
- f_number: 2.88
- half_field_deg: 6.37
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and apparatus having the
same". It has 17 elements and 4 aspheric surfaces. The focal length is 193.86 mm at f/2.88, with a
half field of 6.37 degrees.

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
- Half field: 6.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.262 | 3.7 | 1.48749 / 70.2 | element 1 |
| 2 | 1040.268 | 0.16 | air |  |
| 3 | 89.135 | 9.61 | 1.497 / 81.5 | element 2 |
| 4 | -466.47 | 0.16 | air |  |
| 5 | 76.591 | 10.21 | 1.497 / 81.5 | element 3 |
| 6 | -256.118 | 5.43 | 1.77633 / 50 | element 4 |
| 7 | 161.387 | 23.04 | air |  |
| 8 | 46.441 | 1.97 | 1.87912 / 39.4 | element 5 |
| 9 | 29.971 | 7.12 | 1.49626 / 82.2 | element 6 |
| 10 | 256.375 | 2.53 | air |  |
| 11 | infinity | 2.88 | air | stop |
| 12 | 5386.597 | 1.77 | 1.84051 / 31.4 | element 7 |
| 13 | 40.149 | 3.39 | air |  |
| 14 | -179.195 | 1.77 | 1.85486 / 41.9 | element 8 |
| 15 | 43.546 | 4.34 | 1.91994 / 19 | element 9 |
| 16 | 3763.832 | 15.23 | air |  |
| 17 | 169.526 | 7.19 | 1.92302 / 18.9 | element 10 |
| 18 | 68.493 | 1.91 | air |  |
| 19 | 62.961 | 6.27 | 1.58313 / 59.4 | element 11 |
| 20 | -57.081 | 1.87 | air | asphere |
| 21 | 40.089 | 5.73 | 1.497 / 81.5 | element 12, asphere |
| 22 | -65.762 | 1.72 | air | asphere |
| 23 | -96.55 | 1.81 | 1.58313 / 59.4 | element 13 |
| 24 | 32.706 | 6.19 | air | asphere |
| 25 | -53.257 | 1.99 | 1.49691 / 81.7 | element 14 |
| 26 | 80.104 | 2.95 | air |  |
| 27 | 273.792 | 10.01 | 1.56045 / 44.6 | element 15 |
| 28 | -33.197 | 6.36 | air |  |
| 29 | -31.476 | 2 | 1.4967 / 81.9 | element 16 |
| 30 | 103.437 | 0.13 | air |  |
| 31 | 45.287 | 6.83 | 1.51332 / 56.3 | element 17 |
| 32 | -275.551 | 26.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 3.6569E-06 | -4.0139E-09 | 3.99705E-12 | -3.36245E-16 |
| 21 | 0 | 1.2301E-06 | 1.30868E-08 | -8.01089E-11 | 2.13661E-13 |
| 22 | 0 | 6.54254E-07 | 1.19822E-08 | -6.86727E-11 | 1.78656E-13 |
| 24 | 0 | -1.78967E-06 | 1.24701E-08 | -4.27471E-11 | 9.31861E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 193.86 | mm | 0.775 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 26.48 | mm | 0.106 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.37 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
