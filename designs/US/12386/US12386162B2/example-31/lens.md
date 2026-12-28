# Camera lens, 12 elements, 85 mm, f/1.42

- lens: US12386162B2/example-31
- source: US12386162B2
- example: Example 31, TABLE-US-00031 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.42
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 12 elements and 2 aspheric surfaces. The focal length is 85 mm
at f/1.42, with a half field of 14.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.06766 | 3 | 1.6727 / 32.2 | element 1 |
| 2 | 104.61579 | 5.11 | air |  |
| 3 | 243.58488 | 6.5 | 1.94595 / 18 | element 2 |
| 4 | -628.66078 | 0.3 | air |  |
| 5 | 109.12437 | 16.5 | 1.59282 / 68.6 | element 3 |
| 6 | -110.85187 | 0.1 | air |  |
| 7 | 63.25612 | 11.5 | 1.7725 / 49.6 | element 4, asphere |
| 8 | 360.60495 | 0.2 | air |  |
| 9 | 52.11101 | 8.5 | 1.59282 / 68.7 | element 5 |
| 10 | 88.79834 | 0.2 | air |  |
| 11 | 71.03249 | 8.5 | 1.59282 / 68.6 | element 6 |
| 12 | -790.772 | 2.5 | 1.85025 / 30 | element 7 |
| 13 | 30.29304 | 9.299 | air |  |
| 14 | infinity | 23.433 | air | stop |
| 15 | -35.50553 | 1.5 | 1.6727 / 32.2 | element 8 |
| 16 | -19114.075 | 1.5 | air |  |
| 17 | 96.59624 | 6 | 1.77377 / 47.2 | element 9 |
| 18 | -65.15132 | 1.5 | air | asphere |
| 19 | -154.43166 | 6 | 1.497 / 81.6 | element 10 |
| 20 | -40.92465 | 3.5 | air |  |
| 21 | -793.0936 | 4 | 1.94595 / 18 | element 11 |
| 22 | -123.62638 | 9.551 | air |  |
| 23 | -59.68219 | 2 | 1.64769 / 33.7 | element 12 |
| 24 | 388.46258 | 11.071 | air |  |
| 25 | infinity | 2 | 1.5168 / 63.9 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.31502E-07 | -4.6901E-11 | 1.13722E-14 | -8.3454E-18 |
| 18 | 0 | 2.9656E-06 | 2.23513E-09 | -5.41262E-12 | 7.26232E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00031 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 14.071 | mm | 0.0563 | printed | TABLE-US-00031 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.2 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
