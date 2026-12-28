# Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8159755B2/example-4
- source: US8159755B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 43.7 to 8.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 8 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to 6,
with a half field of 43.7 to 8.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.4 | 43.695 | 14.78 | 2.05 | 2.78 |
| 2 | 10.6 | 5.4 | 19.595 | 4.68 | 7.61 | 2.95 |
| 3 | 23.06 | 6 | 8.99 | 0.15 | 19.97 | 3.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.761 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.598 | 1.3 | air | asphere |
| 3 | 10.221 | 1.8 | 2.0018 / 19.3 | element 2 |
| 4 | 24.961 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 4.803 | 1.8 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -24.28 | 0.1 | air | asphere |
| 8 | 49.783 | 1.4 | 2.00069 / 25.46 | element 4 |
| 9 | 3.452 | 0.4 | air |  |
| 10 | 6.315 | 1.3 | 1.5254 / 56 | element 5, asphere |
| 11 | -14.385 | 0.5 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -100 | 0.6 | 1.883 / 40.76 | element 6 |
| 14 | 11 | 2.3 | 1.83481 / 42.71 | element 7 |
| 15 | -13.46 | d15 | air |  |
| 16 | -9.8 | 0.7 | 1.5254 / 56 | element 8, asphere |
| 17 | -22.932 | 0.1 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -8.286 | 2.70135E-04 | -3.06139E-06 | 6.07043E-09 |
| 2 | -0.52 | 1.3196E-04 | 8.17043E-06 | -2.42436E-07 |
| 6 | 0 | -7.90621E-04 | 1.36276E-05 | -7.01844E-08 |
| 7 | 0 | 9.5354E-04 | 4.69789E-05 | -3.19366E-06 |
| 10 | 0 | 2.94676E-03 | 2.84517E-04 | 2.20035E-05 |
| 11 | 0 | 2.90009E-04 | -5.95917E-05 | 4.57609E-05 |
| 16 | 0 | -1.17898E-03 | 2.18877E-05 | 0 |
| 17 | 0 | -7.51401E-05 | 3.8501E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.695 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
- **Doubtful value** `bf_2` (calculated 1.63724): one BF (1.63) printed for all positions; the table
  gives 1.637.
- **Doubtful value** `bf_3` (calculated 1.6426): one BF printed for all positions; the table gives
  1.643.
