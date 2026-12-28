# Camera lens, 10 elements, 28.6 mm, f/1.85

- lens: US11714260B2/example-1
- source: US11714260B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.6
- f_number: 1.85
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, and image
pickup apparatus". It has 10 elements and one aspheric surface. The focal length is 28.6 mm at
f/1.85, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.725 | 1.5 | 1.51633 / 64.1 | element 1 |
| 2 | 17.847 | 13.73 | air |  |
| 3 | 30.903 | 3.94 | 1.90043 / 37.4 | element 2 |
| 4 | -170.378 | 3.36 | air |  |
| 5 | -200.954 | 4 | 1.91082 / 35.3 | element 3 |
| 6 | -21.588 | 1 | 1.72825 / 28.5 | element 4 |
| 7 | 90.491 | 2.02 | air |  |
| 8 | infinity | 3.27 | air | stop |
| 9 | 70.847 | 1.74 | 1.804 / 46.5 | element 5 |
| 10 | -300.114 | 3.64 | air |  |
| 11 | -18.714 | 1 | 1.85478 / 24.8 | element 6 |
| 12 | 38.885 | 5.54 | 1.497 / 81.5 | element 7 |
| 13 | -28.697 | 0.15 | air | asphere |
| 14 | 248.946 | 4.85 | 1.95375 / 32.3 | element 8 |
| 15 | -29.607 | 4.37 | air |  |
| 16 | -66.159 | 2.2 | 1.72916 / 54.7 | element 9 |
| 17 | -40.851 | 10 | air |  |
| 18 | -23.83 | 1.5 | 1.51742 / 52.4 | element 10 |
| 19 | -45.53 | 13.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | 1.51499E-05 | -1.89505E-08 | 4.59451E-10 | -1.29807E-12 | -2.87757E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.6 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.2 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.1 deg | 20.15 | mm | 0.403 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
