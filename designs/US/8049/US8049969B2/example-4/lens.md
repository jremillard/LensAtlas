# Zoom lens, 9 elements, 4.53 to 30.44 mm, f/2.9 to 5.91

- lens: US8049969B2/example-4
- source: US8049969B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 30.44
- f_number: 2.9 to 5.91
- half_field_deg: 42.09 to 6.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 8 aspheric surfaces. The focal length is 4.53 to 30.44 mm at
f/2.9 to 5.91, with a half field of 42.09 to 6.62 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 2.9 | 42.095 | 27.24 | 1.45 | 2.1 | 1.73 |
| 2 | 14.96 | 4.91 | 13.335 | 5.62 | 5.24 | 7.14 | 4.74 |
| 3 | 30.44 | 5.91 | 6.625 | 1.75 | 16.31 | 11.17 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -133.36 | 0.69 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 7.192 | 3.1 | air | asphere |
| 3 | 8.307 | 2 | 2.00179 / 19.31 | element 2, asphere |
| 4 | 10.18 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 8.477 | 1.8 | 1.51633 / 64.14 | element 3, asphere |
| 7 | -86.437 | 0.05 | air | asphere |
| 8 | 30 | 2.17 | 1.497 / 81.54 | element 4 |
| 9 | -18.06 | 0.05 | air |  |
| 10 | 8.91 | 2.29 | 1.85135 / 40.1 | element 5 |
| 11 | -372.951 | 0.5 | 2.0033 / 28.27 | element 6 |
| 12 | 5.2 | 1 | air |  |
| 13 | 19.292 | 1.3 | 1.497 / 81.54 | element 7 |
| 14 | 3373.312 | d14 | air |  |
| 15 | -11.798 | 0.74 | 1.497 / 81.54 | element 8 |
| 16 | -22.991 | d16 | air |  |
| 17 | 80.176 | 2.8 | 1.7859 / 44.2 | element 9, asphere |
| 18 | -17.341 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.12592E-04 | -4.30282E-06 | 1.89043E-08 | 0 |
| 2 | 0 | -1.37497E-04 | 1.32943E-05 | -2.00135E-07 | -4.97722E-10 |
| 3 | 0 | -6.91922E-04 | 5.32327E-06 | -1.52923E-08 | 0 |
| 4 | 0 | -6.3136E-04 | 6.46909E-06 | 0 | 0 |
| 6 | 0 | -4.21342E-04 | -2.71867E-06 | -1.11765E-07 | 0 |
| 7 | 0 | -2.53614E-05 | -2.86488E-06 | -6.13338E-08 | 0 |
| 17 | 0 | -1.74846E-04 | -9.02334E-07 | 6.10496E-08 | -1.95371E-09 |
| 18 | 0 | -1.0184E-04 | -1.75332E-06 | 8.58073E-08 | -1.87037E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.24 | mm | 0.013 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.095 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.96 | mm | 0.0598 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.24 | mm | 0.025 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 30.44 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.01 | mm | 0.02 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.53739): image height 3.84 is reached only with distortion
  correction; real trace at the printed half angle 42.095 gives 3.54.
