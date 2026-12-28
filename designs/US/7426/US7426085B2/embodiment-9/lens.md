# Zoom lens, 12 elements, 5.6 to 55.95 mm, f/2.89 to 4.09

- lens: US7426085B2/embodiment-9
- source: US7426085B2
- example: Embodiment 9, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 55.95
- f_number: 2.89 to 4.09
- half_field_deg: 29.74 to 3.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Lens barrel, imaging device
and camera". It has 12 elements and 3 aspheric surfaces. The focal length is 5.6 to 55.95 mm at
f/2.89 to 4.09, with a half field of 29.74 to 3.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.89 | 29.74 | 0.6 | 20.574 | 6.68 | 8.857 | 1.092654 |
| 2 | 17.79 | 3.9 | 10.2 | 10.26 | 8.417 | 9.145 | 18.55 | 1.079633 |
| 3 | 55.95 | 4.09 | 3.27 | 19.46 | 2.1 | 16.903 | 17.109 | 1.107141 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.306 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 23.123 | 4.6 | 1.497 / 81.61 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 29.072 | 2.9 | 1.7725 / 49.65 | element 3 |
| 5 | 100.377 | d5 | air |  |
| 6 | 100.377 | 0.65 | 1.835 / 42.97 | element 4 |
| 7 | 6.648 | 2.494 | air |  |
| 8 | infinity | 9 | 1.62299 / 58.11 |  |
| 9 | infinity | 0.508 | air |  |
| 10 | -20.073 | 0.72 | 1.58913 / 61.24 | element 5 |
| 11 | 16.959 | 0.485 | air |  |
| 12 | 86.423 | 2 | 2.0017 / 20.65 | element 6 |
| 13 | -32.952 | d13 | air | asphere |
| 14 | infinity | 1.8 | air | stop |
| 15 | 11.148 | 2 | 1.74993 / 45.37 | element 7, asphere |
| 16 | -74.815 | 2.971 | air |  |
| 17 | 11.301 | 1.8 | 1.6516 / 58.44 | element 8 |
| 18 | -29.458 | 0.6 | 1.78472 / 25.72 | element 9 |
| 19 | 6.79 | d19 | air |  |
| 20 | 10.397 | 1.8 | 1.5145 / 63.05 | element 10, asphere |
| 21 | 23.685 | d21 | air |  |
| 22 | 13.408 | 2.15 | 1.6968 / 55.48 | element 11 |
| 23 | -13.408 | 0.6 | 1.7552 / 27.52 | element 12 |
| 24 | -42.027 | 0.5 | air |  |
| 25 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.06522E-04 | -1.91684E-06 | 1.28833E-07 | -5.4428E-09 |
| 15 | 0 | -8.60597E-05 | -4.99882E-07 | 2.58698E-08 | -8.97107E-10 |
| 20 | 0 | -9.69197E-05 | 1.54946E-08 | -1.34116E-08 | 2.86781E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 17.79 | mm | 0.0712 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 55.95 | mm | 0.224 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
