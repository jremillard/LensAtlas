# Zoom lens, 10 elements, 5.1 to 48.86 mm, f/3.33 to 6.06

- lens: US7907349B2/example-2
- source: US7907349B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.86
- f_number: 3.33 to 6.06
- half_field_deg: 41.01 to 4.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 7 aspheric surfaces. The focal length is 5.1 to 48.86 mm at
f/3.33 to 6.06, with a half field of 41.01 to 4.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.33 | 41.01 | 0.3 | 17.01 | 5.89 | 2.71 |
| 2 | 15.8 | 5.09 | 12.98 | 9.38 | 8.48 | 15.58 | 2.4 |
| 3 | 48.86 | 6.06 | 4.32 | 18.91 | 1.9 | 20.81 | 3.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.769 | 1 | 1.92286 / 20.88 | element 1 |
| 2 | 18.083 | 3.9 | 1.59201 / 67.02 | element 2 |
| 3 | -101.321 | d3 | air | asphere |
| 4 | -56120.752 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.378 | 3.1 | air | asphere |
| 6 | -39.786 | 1.72 | 1.94595 / 17.98 | element 4 |
| 7 | -11.667 | 0.7 | 1.864 / 40.58 | element 5 |
| 8 | -34.361 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.346 | 2.64 | 1.58313 / 59.46 | element 6, asphere |
| 11 | -36.165 | 0.1 | air | asphere |
| 12 | 7.526 | 1.8 | 1.497 / 81.54 | element 7 |
| 13 | -6.17 | 0.44 | 1.60342 / 38.03 | element 8 |
| 14 | 4.042 | d14 | air |  |
| 15 | 19.114 | 2.62 | 1.497 / 81.54 | element 9 |
| 16 | -17.759 | d16 | air |  |
| 17 | 46.247 | 1.2 | 1.497 / 81.54 | element 10 |
| 18 | -40.056 | 0.3 | air | asphere |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.03539E-05 | -9.5734E-09 | -1.81668E-11 | 5.24064E-14 | 0 |
| 4 | 0 | -4.61876E-04 | 8.74262E-06 | -5.44739E-08 | -2.04947E-10 | 4.54485E-12 |
| 5 | 0 | -5.83876E-04 | -1.71899E-05 | 1.28991E-06 | -7.68821E-08 | 1.14268E-09 |
| 8 | 0 | -2.78935E-04 | -8.14486E-07 | -3.16386E-07 | 2.10119E-08 | -5.58487E-10 |
| 10 | 0 | 8.47519E-05 | -3.87995E-06 | 8.96763E-06 | -8.51231E-07 | 5.42333E-08 |
| 11 | 0 | 1.13953E-03 | 1.31784E-05 | 1.20834E-05 | -8.57713E-07 | 7.70524E-08 |
| 18 | 0 | 1.33179E-03 | -1.05913E-04 | 8.70045E-08 | 3.74188E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.76 | mm | 0.00704 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.01 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.76 | mm | 0.0079 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 48.86 | mm | 0.195 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.76 | mm | 0.0244 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 1.74896), `ih_1` (calculated 3.65627), `bf_2` (calculated 1.74727), `bf_3` (calculated
  1.73448). The patent means something else, or the number was misread.
