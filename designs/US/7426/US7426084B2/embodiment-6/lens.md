# Zoom lens, 9 elements, 5.76 to 32.97 mm, f/2.92 to 5.86

- lens: US7426084B2/embodiment-6
- source: US7426084B2
- example: Embodiment 6, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.76 to 32.97
- f_number: 2.92 to 5.86
- half_field_deg: 30.33 to 5.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 9 elements and 3 aspheric surfaces. The focal length is
5.76 to 32.97 mm at f/2.92 to 5.86, with a half field of 30.33 to 5.64 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.76 | 2.92 | 30.33 | 0.8 | 23.521 | 2.799 | 4.565 | 1.112851 |
| 2 | 13.76 | 3.96 | 13.11 | 9.5 | 14.525 | 13.046 | 3.254 | 1.066986 |
| 3 | 32.97 | 5.86 | 5.64 | 13.037 | 1.4 | 26.98 | 2.514 | 1.100911 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.448 | 3.835 | 1.72916 / 54.7 | element 1 |
| 2 | 261.863 | d2 | air |  |
| 3 | 52.775 | 1 | 1.834 / 37.3 | element 2 |
| 4 | 8.288 | 3.508 | air |  |
| 5 | infinity | 11 | 1.58913 / 61.3 |  |
| 6 | infinity | 0.323 | air |  |
| 7 | -69.338 | 0.8 | 1.8047 / 41 | element 3 |
| 8 | 14.737 | 0.792 | air | asphere |
| 9 | 19.229 | 2.3 | 1.84666 / 23.8 | element 4 |
| 10 | -49.225 | d10 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 7.552 | 1.8 | 1.72916 / 54.7 | element 5 |
| 13 | 47.305 | 1.619 | air |  |
| 14 | 8.803 | 1.9 | 1.66547 / 55.2 | element 6, asphere |
| 15 | -87.326 | 0.7 | 1.84666 / 23.8 | element 7 |
| 16 | 5.147 | d16 | air |  |
| 17 | 8.381 | 0.876 | 1.66547 / 55.2 | element 8, asphere |
| 18 | 8.456 | 1.99 | 1.7552 / 27.5 | element 9 |
| 19 | 28.138 | d19 | air |  |
| 20 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -8.41E-05 | 1.16E-06 | -5.72E-08 | 8.15E-10 |
| 14 | 0 | -3.6E-04 | -1.68E-05 | 1.4E-06 | -9.77E-08 |
| 17 | 0 | 9.09E-06 | 2.92E-06 | -1.42E-07 | 2.86E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.76 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.76 | mm | 0.055 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 32.97 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
