# Camera lens, 12 elements, 85 mm, f/1.24

- lens: US10866390B2/embodiment-4
- source: US10866390B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.24
- half_field_deg: 14.28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 12 elements and one aspheric surface. The focal length is 85 mm at f/1.24, with a
half field of 14.28 degrees.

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
- Half field: 14.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.805 | 6.04 | 1.6968 / 55.5 | element 1 |
| 2 | 150 | 0.3 | air |  |
| 3 | 48.997 | 10.59 | 1.497 / 81.5 | element 2 |
| 4 | 112.314 | 0.3 | air |  |
| 5 | 44.793 | 14.92 | 1.497 / 81.5 | element 3 |
| 6 | 178.34 | 0.5 | air |  |
| 7 | 78.439 | 4.67 | 1.72047 / 34.7 | element 4, asphere |
| 8 | 27.087 | 12.25 | air |  |
| 9 | infinity | 9.33 | air | stop |
| 10 | -64.767 | 1.6 | 1.66565 / 35.6 | element 5 |
| 11 | 90.627 | 8.98 | 1.83481 / 42.7 | element 6 |
| 12 | -61.973 | 2.16 | air |  |
| 13 | -34.695 | 1.6 | 1.5927 / 35.3 | element 7 |
| 14 | 103.606 | 6.42 | 1.90043 / 37.4 | element 8 |
| 15 | -52.401 | 1.93 | air |  |
| 16 | 143.075 | 13.75 | 1.804 / 46.5 | element 9 |
| 17 | -36.574 | 2.5 | 1.6727 / 32.1 | element 10 |
| 18 | 213.011 | 7.26 | air |  |
| 19 | -46.532 | 2 | 1.48749 / 70.2 | element 11 |
| 20 | 934.103 | 3.7 | 1.90043 / 37.4 | element 12 |
| 21 | -129.514 | 13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.32313E-06 | -3.85588E-11 | 1.21051E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13 | mm | 0.052 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.28 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
