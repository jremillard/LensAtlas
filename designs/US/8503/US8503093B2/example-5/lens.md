# Zoom lens, 6 elements, 4.12 to 19.4 mm, f/2.68 to 7.16

- lens: US8503093B2/example-5
- source: US8503093B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.12 to 19.4
- f_number: 2.68 to 7.16
- half_field_deg: 40.04 to 9.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 6 elements and 4 aspheric surfaces. The focal length is 4.12 to
19.4 mm at f/2.68 to 7.16, with a half field of 40.04 to 9.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 4.12 | 2.68 | 40.04 | 10.838 | 2.91 |
| 2 | 8.94 | 4.09 | 19.95 | 4.059 | 7.609 |
| 3 | 19.4 | 7.16 | 9.54 | 0.934 | 17.806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -182.1496 | 0.6 | 1.6968 / 55.52 | element 1 |
| 2 | 4.3497 | 1.15 | air |  |
| 3 | 6.5115 | 1.65 | 1.6074 / 27 | element 2, asphere |
| 4 | 14.2205 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 5.4468 | 1.4 | 1.59201 / 67.05 | element 3, asphere |
| 7 | -11.533 | 0.1 | air |  |
| 8 | 3.7043 | 1.45 | 1.6968 / 55.52 | element 4 |
| 9 | -17.8839 | 0.4 | 1.801 / 34.96 | element 5 |
| 10 | 2.4415 | d10 | air |  |
| 11 | 1000 | 1.85 | 1.5311 / 55.91 | element 6 |
| 12 | -6.9478 | 1.542 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.0284 | -4.99236E-04 | 1.29842E-05 | -7.35509E-06 | 3.7711E-07 |
| 4 | -5.4453 | -4.69828E-04 | 2.45045E-05 | -1.00766E-05 | 5.5925E-07 |
| 6 | -0.9017 | -3.92054E-04 | 4.86503E-06 | -2.76862E-06 | 0 |
| 12 | -7.5208 | -1.32246E-03 | 1.481E-05 | 1.77832E-06 | -6.60718E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.12 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.91 | mm | 0.0116 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.04 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.94 | mm | 0.0358 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.91 | mm | 0.0116 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.95 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.91 | mm | 0.0116 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.54 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
