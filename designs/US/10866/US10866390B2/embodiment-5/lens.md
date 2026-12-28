# Camera lens, 12 elements, 95 mm, f/1.26

- lens: US10866390B2/embodiment-5
- source: US10866390B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 95
- f_number: 1.26
- half_field_deg: 12.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 12 elements and one aspheric surface. The focal length is 95 mm at f/1.26, with a
half field of 12.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.548 | 8.89 | 1.6968 / 55.5 | element 1 |
| 2 | 150 | 0.3 | air |  |
| 3 | 56.578 | 14.91 | 1.497 / 81.5 | element 2 |
| 4 | 243.034 | 0.3 | air |  |
| 5 | 49.543 | 13.26 | 1.497 / 81.5 | element 3 |
| 6 | 153.368 | 0.5 | air |  |
| 7 | 113.69 | 10 | 1.72047 / 34.7 | element 4, asphere |
| 8 | 28.623 | 11.65 | air |  |
| 9 | infinity | 9.33 | air | stop |
| 10 | -66.946 | 3 | 1.66565 / 35.6 | element 5 |
| 11 | 82.011 | 10.14 | 1.83481 / 42.7 | element 6 |
| 12 | -67.09 | 1.88 | air |  |
| 13 | -36.739 | 2 | 1.5927 / 35.3 | element 7 |
| 14 | 91.601 | 7.47 | 1.90043 / 37.4 | element 8 |
| 15 | -60.606 | 1.5 | air |  |
| 16 | 129.962 | 10.12 | 1.804 / 46.5 | element 9 |
| 17 | -34.529 | 2.5 | 1.6727 / 32.1 | element 10 |
| 18 | 249.829 | 5.85 | air |  |
| 19 | -40.287 | 4 | 1.48749 / 70.2 | element 11 |
| 20 | 591.791 | 7.21 | 1.90043 / 37.4 | element 12 |
| 21 | -78.638 | 13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -6.69904E-07 | 1.0385E-10 | 1.67742E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 95 | mm | 0.38 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13 | mm | 0.052 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.83 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
