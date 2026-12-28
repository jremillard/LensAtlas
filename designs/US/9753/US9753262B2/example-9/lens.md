# Zoom lens, 10 elements, 12.88 to 48.46 mm, f/2.8 to 5

- lens: US9753262B2/example-9
- source: US9753262B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.88 to 48.46
- f_number: 2.8 to 5
- half_field_deg: 35.45 to 13.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus having the
same". It has 10 elements and 8 aspheric surfaces. The focal length is 12.88 to 48.46 mm at f/2.8 to
5, with a half field of 35.45 to 13.07 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.88 | 2.8 | 35.45 | 29.95 | 2.14 | 2.57 | 2.68 | 1.8 |
| 2 | 22.96 | 3.5 | 24.5 | 11.47 | 2.6 | 5.6 | 3.27 | 6.96 |
| 3 | 48.46 | 5 | 13.07 | 0.39 | 5.12 | 10.68 | 15.52 | 8.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.464 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 15.692 | 3 | air | asphere |
| 3 | 50.083 | 2.14 | 2.00178 / 19.3 | element 2, asphere |
| 4 | -350 | d4 | air |  |
| 5 | infinity | -0.1 | air |  |
| 6 | 19.235 | 3.03 | 1.76002 / 35.7 | element 3, asphere |
| 7 | -120.502 | 0.5 | air | asphere |
| 8 | 16.639 | 3.12 | 1.58868 / 61.2 | element 4 |
| 9 | -436.095 | 0.5 | 1.87366 / 23.6 | element 5 |
| 10 | 14.869 | 2.35 | air |  |
| 11 | infinity | 7.58 | air | stop |
| 12 | 26.441 | 3.7 | 1.60731 / 60.1 | element 6 |
| 13 | -29.864 | d13 | air | asphere |
| 14 | -19.155 | 1 | 1.6943 / 30.2 | element 7 |
| 15 | -30.867 | d15 | air |  |
| 16 | 37.08 | 1.78 | 1.58698 / 61.3 | element 8 |
| 17 | 373.33 | 1.9 | air |  |
| 18 | -17.777 | 0.7 | 1.85135 / 40.1 | element 9, asphere |
| 19 | 131.738 | d19 | air | asphere |
| 20 | 56.907 | 4 | 1.87803 / 35.3 | element 10 |
| 21 | -65.228 | d21 | air |  |
| 22 | infinity | 1.55 | 1.51633 / 64.1 |  |
| 23 | infinity | 2.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.69508E-05 | -8.67214E-08 | 1.54993E-10 |
| 2 | 0 | -1.86267E-05 | 9.27956E-09 | -8.21305E-10 |
| 3 | 0 | 4.63009E-06 | 7.80328E-08 | -4.81936E-11 |
| 6 | -0.957758 | 7.20168E-06 | -3.3335E-08 | 0 |
| 7 | 0 | 8.57196E-06 | -4.53608E-08 | 0 |
| 13 | 0 | 0 | 4.26293E-08 | 3.59218E-10 |
| 18 | 0 | -2.85668E-06 | 1.21173E-06 | -1.00968E-08 |
| 19 | 0 | 9.91742E-06 | 8.92744E-07 | -8.10319E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.88 | mm | 0.0515 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.45 deg, position 1 | 9.17 | mm | 0.183 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 22.96 | mm | 0.0918 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.5 deg, position 2 | 10.46 | mm | 0.209 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 48.46 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.72 | mm | 0.0469 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.07 deg, position 3 | 11.25 | mm | 0.225 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 7.83066), `ih_2` (calculated 9.82904): the printed height
  is that without distortion.
