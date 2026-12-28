# Wide-angle lens, 5 elements, 1.851 mm, f/2.1

- lens: US8416510B2/table-1
- source: US8416510B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.851
- f_number: 2.1
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and 4
aspheric surfaces. The focal length is 1.851 mm at f/2.1, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.406 | 0.6 | 1.835 / 43 | element 1 |
| 2 | 2.35 | 2.3 | air |  |
| 3 | -9.641 | 3.5 | 1.56116 / 56 | element 2, asphere |
| 4 | -3.702 | 0.2 | air | asphere |
| 5 | infinity | 0.3 | air | stop |
| 6 | 4.218 | 1 | 1.53116 / 56 | element 3, asphere |
| 7 | -9.297 | 0.1 | air | asphere |
| 8 | 8.785 | 1.8 | 1.618 / 63.4 | element 4 |
| 9 | -1.809 | 0.6 | 1.84666 / 23.8 | element 5 |
| 10 | -7.761 | 0.7 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 12 | infinity | 1.3775 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -1.573655E-02 | -7.165392E-04 |
| 4 | -6.959594 | -1.041797E-02 | 1.084409E-03 |
| 6 | 0 | 1.572407E-02 | -1.053072E-03 |
| 7 | -18.50646 | 5.272065E-03 | 1.655956E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.851 | mm | 0.0074 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
