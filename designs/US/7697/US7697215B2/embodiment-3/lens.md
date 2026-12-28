# Zoom lens, 7 elements, 5.95 to 17.35 mm, f/2.88 to 5.18

- lens: US7697215B2/embodiment-3
- source: US7697215B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 17.35
- f_number: 2.88 to 5.18
- half_field_deg: 31.71 to 11.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 5.95 to 17.35 mm at f/2.88 to 5.18,
with a half field of 31.71 to 11.62 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.88 | 31.715 | 13.936 | 4.456 | 3.653 | 1.12312 |
| 2 | 10.04 | 3.67 | 19.895 | 5.938 | 9.702 | 3.175 | 1.126495 |
| 3 | 17.35 | 5.18 | 11.62 | 1.417 | 18.884 | 1.523 | 1.111465 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.644 | 1.35 | 1.75016 / 45.05 | element 1 |
| 2 | 4.924 | 1.7 | air | asphere |
| 3 | 8.464 | 1.35 | 1.84666 / 23.78 | element 2 |
| 4 | 18.924 | d4 | air |  |
| 5 | infinity | 0.9 | air | stop |
| 6 | 5.113 | 1.25 | 1.80431 / 40.87 | element 3, asphere |
| 7 | 9.677 | 0.3 | air |  |
| 8 | 7.409 | 1 | 1.72916 / 54.66 | element 4 |
| 9 | 19.573 | 0.5 | 1.84666 / 23.78 | element 5 |
| 10 | 4.303 | 0.5 | air |  |
| 11 | 18.981 | 0.8 | 1.7725 / 49.65 | element 6 |
| 12 | -20.696 | d12 | air |  |
| 13 | 14.734 | 1.45 | 1.66547 / 55.18 | element 7, asphere |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 2.04 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.58025 | -6.08937E-05 | 2.71922E-06 | -2.04421E-07 | 2.41794E-09 |
| 6 | -0.459131 | 8.20384E-05 | -1.42292E-06 | 7.67524E-07 | -2.13672E-08 |
| 13 | 0 | -1.88297E-04 | 2.18481E-05 | -1.33504E-06 | 3.12118E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.35 | mm | 0.0694 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
