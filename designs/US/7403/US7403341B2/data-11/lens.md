# Zoom lens, 4 elements, 5.909 to 17.11 mm, f/3.35 to 5.67

- lens: US7403341B2/data-11
- source: US7403341B2
- example: Numerical Data 11, TABLE-US-00032 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.909 to 17.11
- f_number: 3.35 to 5.67
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 4 elements and 3 aspheric surfaces. The focal length is 5.909 to
17.11 mm at f/3.35 to 5.67. The table gives 3 positions.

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
| 1 | 5.909 | 3.35 | not given | 12.46 | 8.4 |
| 2 | 11.818 | 4.57 | not given | 4.1 | 13.1 |
| 3 | 17.11 | 5.67 | not given | 1.51 | 17.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.974 | 1 | 1.7432 / 49.34 | element 1 |
| 2 | 4.359 | 1.59 | air | asphere |
| 3 | 6.938 | 1.83 | 2.0033 / 28.27 | element 2 |
| 4 | 11.039 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.141 | 3.59 | 1.497 / 81.61 | element 3, asphere |
| 7 | -7.008 | 1.53 | 1.68893 / 31.08 | element 4 |
| 8 | -35.323 | d8 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.835 | 6.72372E-04 | -8.32895E-06 | 1.03527E-07 | 0 |
| 6 | -0.825 | 1.18328E-03 | 1.04436E-04 | -8.4112E-06 | 8.39173E-07 |
| 8 | 0 | 2.25904E-03 | 2.54243E-04 | -2.28439E-05 | 4.60983E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.909 | mm | 0.0236 | printed | TABLE-US-00032 or the text next to it |
| f_2 | focal length | position 2 | 11.818 | mm | 0.0473 | printed | TABLE-US-00032 or the text next to it |
| f_3 | focal length | position 3 | 17.11 | mm | 0.0684 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
