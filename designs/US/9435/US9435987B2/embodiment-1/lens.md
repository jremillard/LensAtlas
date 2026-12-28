# Camera lens, 10 elements, 10.2 mm, f/1.21

- lens: US9435987B2/embodiment-1
- source: US9435987B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.2
- f_number: 1.21
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Zoom lens and electronic device
including the same". It has 10 elements and 8 aspheric surfaces. The focal length is 10.2 mm at
f/1.21, with a half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.384 | 1.2 | 1.773 / 49.62 | element 1, asphere |
| 2 | 14.867 | 4.43 | air | asphere |
| 3 | -49.44 | 1.2 | 1.437 / 95.1 | element 2 |
| 4 | 76.488 | 0.1 | air |  |
| 5 | 40.035 | 2.21 | 1.946 / 17.98 | element 3 |
| 6 | 391.262 | 14.91 | air |  |
| 7 | 30.92 | 2.27 | 1.775 / 49.13 | element 4, asphere |
| 8 | 84.769 | 0.1 | air | asphere |
| 9 | 26.342 | 2.03 | 1.773 / 49.62 | element 5 |
| 10 | 48.119 | 0.1 | air |  |
| 11 | 17.747 | 3.15 | 1.773 / 49.62 | element 6 |
| 12 | 49.471 | 1.2 | 2.003 / 19.32 | element 7 |
| 13 | 18.425 | 8.26 | air |  |
| 14 | infinity | 2 | air | stop in the patent, stop |
| 15 | 16.557 | 4.31 | 1.862 / 37.59 | element 8, asphere |
| 16 | -32.873 | 0.3 | air | asphere |
| 17 | -426.609 | 1.58 | 1.872 / 22.51 | element 9 |
| 18 | 15.832 | 7.13 | air |  |
| 19 | 22.74 | 3.33 | 1.773 / 49.62 | element 10, asphere |
| 20 | 539.406 | 5.17 | air | asphere |
| 21 | infinity | 1 | 1.517 / 64.2 |  |
| 22 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.160154E-05 | 2.673509E-07 | -1.529224E-09 | 3.461526E-12 |
| 2 | -1 | -3.48452E-05 | 3.201993E-07 | -9.280827E-10 | 7.831004E-13 |
| 7 | 0 | -3.012654E-05 | -1.162708E-07 | 9.18705E-10 | 0 |
| 8 | 0 | -1.757752E-05 | -1.150191E-07 | 1.103233E-09 | 0 |
| 15 | 0 | -4.458744E-05 | -1.505571E-07 | -4.836811E-10 | 0 |
| 16 | 0 | 4.001041E-05 | -2.65687E-07 | 7.197442E-10 | 0 |
| 19 | -1 | 2.64664E-05 | 6.23864E-08 | -1.731331E-09 | 0 |
| 20 | 0 | 5.120252E-05 | -3.43446E-07 | -4.119938E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
