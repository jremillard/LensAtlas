# Wide-angle lens, 9 elements, 6.3 mm, f/2.88

- lens: US12455431B2/example-4
- source: US12455431B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.88
- half_field_deg: 51.42
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image capturing
apparatus including the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.3 mm
at f/2.88, with a half field of 51.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.417 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.242 | 0.4 | 1.883 / 40.8 | element 1 |
| 2 | 3.541 | 3.65 | air |  |
| 3 | -13.689 | 0.35 | 1.497 / 81.6 | element 2 |
| 4 | 6.727 | 1.82 | 1.95375 / 32.3 | element 3 |
| 5 | -21.979 | 0.8 | air |  |
| 6 | infinity | 0.82 | air | stop |
| 7 | 6.613 | 2.38 | 1.59201 / 67 | element 4, asphere |
| 8 | -5.869 | 0.1 | air | asphere |
| 9 | -5.405 | 0.35 | 1.80809 / 22.8 | element 5 |
| 10 | 19.222 | 0.4 | air |  |
| 11 | 10.211 | 1.08 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -15.94 | 2.09 | air | asphere |
| 13 | -16.67 | 0.4 | 1.6398 / 34.5 | element 7 |
| 14 | 15.775 | 1.1 | 1.497 / 81.6 | element 8 |
| 15 | 34.716 | 1.98 | air |  |
| 16 | 38.126 | 1.91 | 1.6707 / 19.3 | element 9, asphere |
| 17 | -22.882 | 0.5 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.71 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -7.20609E-04 | 2.51245E-04 | -1.65099E-04 | 3.41574E-05 | -3.88816E-06 | 0 |
| 8 | 0 | -1.05929E-02 | 1.69234E-03 | -1.53149E-04 | 0 | 0 | 0 |
| 11 | 0 | -8.68169E-03 | 6.06804E-04 | 3.27045E-05 | -3.01469E-06 | 0 | 0 |
| 12 | 0 | -1.27865E-03 | -2.01475E-04 | 7.66873E-05 | -2.42045E-06 | 0 | 0 |
| 16 | 0 | 1.48847E-03 | -2.07594E-04 | 1.309E-05 | -4.07412E-07 | 6.30006E-09 | -3.93673E-11 |
| 17 | 0 | 2.87532E-03 | -2.51549E-04 | 1.12199E-05 | -2.36244E-07 | 1.86665E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.07 | mm | 0.0123 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.417 deg | 6.47 | mm | 0.129 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
