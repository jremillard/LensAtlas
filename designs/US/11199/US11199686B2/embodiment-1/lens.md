# Wide-angle lens, 7 elements, 1.429 mm, f/2

- lens: US11199686B2/embodiment-1
- source: US11199686B2
- example: Embodiment 1, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.429
- f_number: 2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Wide-angle lens and
panoramic imaging system including seven lenses of -++-++ refractive powers and a reflective
element". It has 7 elements and 4 aspheric surfaces. The focal length is 1.429 mm at f/2, with a
half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.467 | 2.6 | 1.945 / 17.9 | element 1 |
| 2 | 5.152 | 4.378 | air |  |
| 3 | -19.238 | 1.652 | 1.743 / 49.3 | element 2, asphere |
| 4 | 3.442 | 1.66 | air | asphere |
| 5 | infinity | 5.2 | 1.945 / 17.9 |  |
| 6 | infinity | 0.5 | air |  |
| 7 | 10.419 | 1.313 | 1.922 / 20.8 | element 3 |
| 8 | -16.341 | 1.287 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 5.65 | 1.07 | 1.833 / 37.2 | element 4 |
| 11 | 83.268 | 1.057 | air |  |
| 12 | -14.545 | 0.48 | 1.945 / 17.9 | element 5 |
| 13 | 2.707 | 1.555 | 1.755 / 52.3 | element 6 |
| 14 | -19.636 | 0.84 | air |  |
| 15 | 3.306 | 2.015 | 1.497 / 81.5 | element 7, asphere |
| 16 | -193.026 | 0.776 | air | asphere |
| 17 | infinity | 0.3 | 1.517 / 64.2 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.5 | 1.517 / 64.2 |  |
| 20 | infinity | 0.377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -9.87 | 9.48E-04 | -7.06E-05 | 2.98E-06 | -4.8E-08 |
| 4 | -2.71 | 9.74E-03 | -1.53E-04 | -1.49E-05 | 3.14E-06 |
| 15 | -0.942 | -1.23E-03 | 2.64E-04 | -2.19E-05 | 1.39E-06 |
| 16 | -58.8 | -6.81E-06 | 2.32E-04 | -2.87E-05 | 1.63E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.429 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
