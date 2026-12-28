# Zoom lens, 4 elements, 5.885 to 17.041 mm, f/3.3 to 5.65

- lens: US7403341B2/data-13
- source: US7403341B2
- example: Numerical Data 13, TABLE-US-00038 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.885 to 17.041
- f_number: 3.3 to 5.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 4 elements and 3 aspheric surfaces. The focal length is 5.885 to
17.041 mm at f/3.3 to 5.65. The table gives 3 positions.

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
| 1 | 5.885 | 3.3 | not given | 12.05 | 8.39 |
| 2 | 11.521 | 4.48 | not given | 4.17 | 13.02 |
| 3 | 17.041 | 5.65 | not given | 1.5 | 17.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 280.308 | 1.16 | 1.8061 / 40.92 | element 1 |
| 2 | 4.306 | 1.27 | air | asphere |
| 3 | 7.232 | 2.09 | 2.00069 / 25.46 | element 2 |
| 4 | 15.661 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.129 | 3.8 | 1.497 / 81.61 | element 3, asphere |
| 7 | -6.751 | 1.44 | 1.68893 / 31.08 | element 4 |
| 8 | -33.079 | d8 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.148 | 9.34434E-04 | 1.43105E-05 | -9.06925E-07 | 2.34642E-08 |
| 6 | -0.227 | -1.66242E-05 | 9.999E-05 | -1.35791E-05 | 1.00549E-06 |
| 8 | 0 | 2.25782E-03 | 2.26033E-04 | -1.07638E-05 | 2.82873E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.885 | mm | 0.0235 | printed | TABLE-US-00038 or the text next to it |
| f_2 | focal length | position 2 | 11.521 | mm | 0.0461 | printed | TABLE-US-00038 or the text next to it |
| f_3 | focal length | position 3 | 17.041 | mm | 0.0682 | printed | TABLE-US-00038 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
