# Wide-angle lens, 6 elements, 2.38 mm, f/2.88

- lens: US10073252B2/data-2
- source: US10073252B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.38
- f_number: 2.88
- half_field_deg: 74.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 6 elements and 3 aspheric surfaces. The focal length is 2.38
mm at f/2.88, with a half field of 74.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 74.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.671 | 0.6 | 1.79136 / 47 | element 1 |
| 2 | 3.509 | 1.35 | air |  |
| 3 | 7.325 | 0.5 | 1.72422 / 54.4 | element 2 |
| 4 | 2.16 | 1.88 | air | asphere |
| 5 | 9.072 | 1.13 | 1.84712 / 23.8 | element 3 |
| 6 | -41.834 | 0.12 | air |  |
| 7 | infinity | 2.2 | air | stop |
| 8 | 7.626 | 2.05 | 1.61881 / 63.9 | element 4, asphere |
| 9 | -4.32 | 0.1 | air | asphere |
| 10 | 8.497 | 0.45 | 1.95906 / 17.5 | element 5 |
| 11 | 3.894 | 2.23 | 1.48749 / 70.2 | element 6 |
| 12 | -20.651 | 4.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -4.28468E-03 | 3.475E-04 | -4.70858E-04 |
| 8 | 0 | -1.56532E-03 | 3.10629E-04 | 0 |
| 9 | 0 | 3.33603E-03 | 9.66173E-05 | 2.93916E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.38 | mm | 0.00952 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.31 | mm | 0.0172 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 74.4 deg | 3.17 | mm | 0.0634 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 3.31474): file data match Table (f and BF agree); real chief
  ray at 74.4 deg lands at 3.31, 3.17 is reached near 71.6 deg; 3.17 is f*tan of the printed
  paraxial half angle (53.12 deg) and may be the nominal sensor height.
