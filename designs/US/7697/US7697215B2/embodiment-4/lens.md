# Zoom lens, 7 elements, 5.95 to 17.35 mm, f/2.87 to 5.17

- lens: US7697215B2/embodiment-4
- source: US7697215B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 17.35
- f_number: 2.87 to 5.17
- half_field_deg: 31.72 to 11.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 5.95 to 17.35 mm at f/2.87 to 5.17,
with a half field of 31.72 to 11.62 degrees. The table gives 3 positions.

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
| 1 | 5.95 | 2.87 | 31.72 | 13.752 | 4.436 | 3.519 | 1.122826 |
| 2 | 10.03 | 3.73 | 19.8 | 6.381 | 10.126 | 2.635 | 1.119103 |
| 3 | 17.35 | 5.17 | 11.615 | 1.498 | 18.382 | 1.847 | 1.09834 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.743 | 1.22 | 1.75016 / 45.05 | element 1 |
| 2 | 4.896 | 1.7 | air | asphere |
| 3 | 8.112 | 1.35 | 1.84666 / 23.78 | element 2 |
| 4 | 16.474 | d4 | air |  |
| 5 | infinity | 0.9 | air | stop |
| 6 | 5.075 | 1.25 | 1.80431 / 40.87 | element 3, asphere |
| 7 | 15 | 0.3 | air |  |
| 8 | 8.701 | 1 | 1.72916 / 54.66 | element 4 |
| 9 | 21.624 | 0.4 | 1.84666 / 23.78 | element 5 |
| 10 | 4.08 | 0.5 | air |  |
| 11 | 17.789 | 1.2 | 1.7725 / 49.65 | element 6 |
| 12 | -27.903 | d12 | air |  |
| 13 | 16.588 | 1.45 | 1.66547 / 55.18 | element 7, asphere |
| 14 | -94.091 | d14 | air |  |
| 15 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.568539 | -2.209E-05 | 1.75179E-06 | -1.4048E-07 | 1.50825E-09 |
| 6 | -0.461647 | 7.53395E-05 | -2.09075E-06 | 7.1789E-07 | -2.38277E-08 |
| 13 | 0 | -1.87866E-04 | 2.07145E-05 | -1.30562E-06 | 3.21645E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 10.03 | mm | 0.0401 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 17.35 | mm | 0.0694 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
