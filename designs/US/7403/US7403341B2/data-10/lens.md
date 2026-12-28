# Zoom lens, 4 elements, 5.62 to 16.279 mm, f/3.38 to 5.69

- lens: US7403341B2/data-10
- source: US7403341B2
- example: Numerical Data 10, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.62 to 16.279
- f_number: 3.38 to 5.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 4 elements and 3 aspheric surfaces. The focal length is 5.62 to
16.279 mm at f/3.38 to 5.69. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 5.62 | 3.38 | not given | 12.68 | 7.83 |
| 2 | 9.998 | 4.32 | not given | 5.2 | 11.24 |
| 3 | 16.279 | 5.69 | not given | 1.5 | 16.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 922.031 | 1.05 | 1.8061 / 40.92 | element 1 |
| 2 | 4.095 | 1.17 | air | asphere |
| 3 | 6.921 | 1.7 | 2.00069 / 25.46 | element 2 |
| 4 | 17.3 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 3.828 | 3.19 | 1.497 / 81.61 | element 3, asphere |
| 7 | -6.086 | 1.67 | 1.68893 / 31.07 | element 4 |
| 8 | -50.863 | d8 | air | asphere |
| 9 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.024 | 8.7924E-04 | 1.70698E-06 | 2.25859E-09 | 1.19042E-08 |
| 6 | -0.033 | -8.00844E-05 | 2.50122E-06 | 6.74718E-06 | -7.28132E-07 |
| 8 | 0 | 3.04106E-03 | 3.34496E-04 | -2.4511E-05 | 8.04457E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.62 | mm | 0.0225 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 9.998 | mm | 0.04 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 16.279 | mm | 0.0651 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
