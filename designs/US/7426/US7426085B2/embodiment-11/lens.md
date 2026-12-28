# Zoom lens, 13 elements, 5.6 to 55.94 mm, f/2.87 to 3.97

- lens: US7426085B2/embodiment-11
- source: US7426085B2
- example: Embodiment 11, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 55.94
- f_number: 2.87 to 3.97
- half_field_deg: 29.75 to 3.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Lens barrel, imaging device
and camera". It has 13 elements and 3 aspheric surfaces. The focal length is 5.6 to 55.94 mm at
f/2.87 to 3.97, with a half field of 29.75 to 3.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.87 | 29.75 | 0.6 | 22.459 | 6.295 | 10.884 | 1.087756 |
| 2 | 17.78 | 3.75 | 10.21 | 12.631 | 9.128 | 9.908 | 20.602 | 1.087775 |
| 3 | 55.94 | 3.97 | 3.27 | 23.49 | 1.9 | 13.587 | 24.151 | 1.10152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.585 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 28.527 | 4.273 | 1.48749 / 70.45 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 30.408 | 3.471 | 1.7725 / 49.65 | element 3 |
| 5 | 106.799 | d5 | air |  |
| 6 | 131.939 | 0.65 | 1.834 / 37.35 | element 4 |
| 7 | 7.696 | 2.587 | air |  |
| 8 | infinity | 10.1 | 1.60602 / 57.44 | element 5 |
| 9 | 25.174 | 0.711 | air | asphere |
| 10 | -35.648 | 0.65 | 1.7725 / 49.65 | element 6 |
| 11 | 14.715 | 2 | 1.84666 / 23.78258 | element 7 |
| 12 | -48.522 | d12 | air |  |
| 13 | infinity | 1.6 | air | stop |
| 14 | 11.653 | 2 | 1.74993 / 45.37 | element 8, asphere |
| 15 | 4504.53 | 2.46 | air |  |
| 16 | 9.179 | 1.8 | 1.6516 / 58.44 | element 9 |
| 17 | 33.066 | 0.6 | 1.84666 / 23.78 | element 10 |
| 18 | 6.653 | d18 | air |  |
| 19 | 12.293 | 2 | 1.48749 / 70.45 | element 11, asphere |
| 20 | 82.68 | d20 | air |  |
| 21 | 12.182 | 2.2 | 1.6968 / 55.48 | element 12 |
| 22 | -12.182 | 0.6 | 1.78472 / 25.72 | element 13 |
| 23 | 54.321 | 0.5 | air |  |
| 24 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.41372E-04 | 1.7801E-06 | -9.48659E-08 | -1.63084E-10 |
| 14 | 0 | -6.03592E-05 | 8.76463E-08 | -1.11835E-08 | 5.17256E-11 |
| 19 | 0 | -6.10466E-05 | 4.15704E-07 | 8.08493E-09 | -5.08154E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 17.78 | mm | 0.0711 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 55.94 | mm | 0.224 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
