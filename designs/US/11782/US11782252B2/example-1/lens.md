# Wide-angle lens, 14 elements, 18.54 mm, f/1.85

- lens: US11782252B2/example-1
- source: US11782252B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.54
- f_number: 1.85
- half_field_deg: 49.41
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 18.54
mm at f/1.85, with a half field of 49.41 degrees.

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
- Half field: 49.409 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.534 | 3.63 | 2.001 / 29.1 | element 1 |
| 2 | 174.045 | 0.25 | air |  |
| 3 | 85.847 | 2.3 | 1.883 / 40.8 | element 2 |
| 4 | 17.994 | 8.44 | air |  |
| 5 | 79.201 | 2 | 1.58313 / 59.4 | element 3, asphere |
| 6 | 18.631 | 6.73 | air | asphere |
| 7 | 38.819 | 4.59 | 1.963 / 24.1 | element 4 |
| 8 | -399.688 | 6.69 | air |  |
| 9 | -29.653 | 1.15 | 1.5927 / 35.3 | element 5 |
| 10 | 104.068 | 1.8 | air |  |
| 11 | 54.406 | 3.5 | 2.001 / 29.1 | element 6 |
| 12 | -72.063 | 4.7 | air |  |
| 13 | infinity | 5.34 | air | stop |
| 14 | 56.675 | 6.43 | 1.497 / 81.5 | element 7 |
| 15 | -17.7 | 0.8 | 2.00272 / 19.3 | element 8 |
| 16 | 191.339 | 0.3 | air |  |
| 17 | 28.557 | 1 | 1.963 / 24.1 | element 9 |
| 18 | 17.548 | 7.23 | 1.713 / 53.9 | element 10 |
| 19 | -60.601 | 2.89 | air |  |
| 20 | 37.284 | 4.55 | 1.98612 / 16.5 | element 11 |
| 21 | -98.995 | 5.32 | air |  |
| 22 | -72.09 | 1.3 | 1.69895 / 30.1 | element 12 |
| 23 | 79.649 | 3.8 | air |  |
| 24 | -77.183 | 1.7 | 1.88202 / 37.2 | element 13, asphere |
| 25 | 86.812 | 0.15 | air | asphere |
| 26 | 36.34 | 7 | 1.497 / 81.5 | element 14 |
| 27 | -138.658 | 12.23 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.85327E-06 | -8.52073E-08 | 2.83672E-10 | -4.82069E-13 |
| 6 | 0 | -2.49473E-05 | -1.68237E-07 | 3.81613E-10 | -1.10838E-12 |
| 24 | 0 | -4.59053E-05 | -5.93749E-08 | -4.47509E-10 | 0 |
| 25 | 0 | 1.28334E-05 | 3.65924E-08 | -1.48455E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.54 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.09 | mm | 0.0564 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.409 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
