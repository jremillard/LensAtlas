# Camera lens, 8 elements, 33.589 mm, f/3.6

- lens: US12817152B2/example-9
- source: US12817152B2
- example: Example 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.589
- f_number: 3.6
- half_field_deg: 38.99
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 33.589 mm at f/3.6, with a half field of 38.99
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.44362 | 0.753 | 1.68948 / 31.02 | element 1, asphere |
| 2 | 16.59289 | 0.2 | air | asphere |
| 3 | 18.52521 | 1.798 | 1.9165 / 31.6 | element 2 |
| 4 | 53.86647 | 1.25 | air |  |
| 5 | infinity | 6.14 | air | stop |
| 6 | 19.0797 | 4 | 1.883 / 39.22 | element 3 |
| 7 | -33.62189 | 1.145 | 1.69895 / 30.13 | element 4 |
| 8 | 25.52515 | 3.248 | air |  |
| 9 | -10.66303 | 1.5 | 1.80301 / 25.53 | element 5, asphere |
| 10 | -15.71497 | 1.56 | air | asphere |
| 11 | 120.06667 | 5.089 | 1.77535 / 50.3 | element 6 |
| 12 | -26.6603 | 14.044 | air |  |
| 13 | -22.96384 | 1.2 | 1.85025 / 30.05 | element 7 |
| 14 | -86.09314 | 0.1 | air |  |
| 15 | 156.16975 | 4.124 | 1.883 / 39.22 | element 8 |
| 16 | -218.6842 | 6.761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.4772634E-05 | 1.2858645E-06 | -2.2859478E-08 | 1.6870353E-10 | 0 | 0 | 0 |
| 2 | 0 | -4.2113873E-05 | 2.0500981E-06 | -4.8021533E-08 | 4.6913708E-10 | 0 | 0 | 0 |
| 9 | 0 | 5.2002728E-04 | 3.7715522E-07 | -3.2519041E-08 | 3.9321407E-10 | -2.8514724E-12 | 3.4925368E-14 | -2.0310519E-16 |
| 10 | 0 | 4.2869338E-04 | -4.9785719E-08 | -1.2961676E-08 | -1.6062831E-11 | 1.2489769E-12 | 4.8441739E-15 | -1.5434907E-16 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 9 | -9.9244973E-22 |
| 10 | 5.6899341E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.589 | mm | 0.134 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 6.761 | mm | 0.027 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
