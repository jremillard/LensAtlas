# Camera lens, 17 elements, 1 mm, f/1.67

- lens: US9170408B2/example-1
- source: US9170408B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.67
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Zoom lens having four lens groups and imaging
device using same". It has 17 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.67,
with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2487.4354 | 0.55 | 1.84666 / 23.78 | element 1 |
| 2 | 13.3326 | 2.59 | 1.497 / 81.54 | element 2 |
| 3 | -57.3944 | 0.02 | air |  |
| 4 | 21.772 | 1.09 | 1.834 / 37.16 | element 3 |
| 5 | 159.5909 | 0.02 | air |  |
| 6 | 10.9492 | 1.29 | 1.83481 / 42.73 | element 4 |
| 7 | 35.8126 | 0.22 | air |  |
| 8 | 9.5935 | 0.2 | 1.83481 / 42.73 | element 5 |
| 9 | 1.7889 | 1.26 | air |  |
| 10 | -6.7526 | 0.18 | 1.83481 / 42.73 | element 6 |
| 11 | 7.313 | 0.03 | air |  |
| 12 | 3.5815 | 1.03 | 1.84666 / 23.78 | element 7 |
| 13 | -4.9605 | 0.18 | 1.83481 / 42.73 | element 8 |
| 14 | 9.6273 | 10.32 | air |  |
| 15 | infinity | 1.24 | air | stop |
| 16 | 11.6014 | 0.64 | 1.6516 / 58.55 | element 9 |
| 17 | -9.8113 | 0.07 | air |  |
| 18 | -8.0972 | 0.2 | 1.83481 / 42.73 | element 10 |
| 19 | 4.8976 | 0.78 | 1.74 / 28.3 | element 11 |
| 20 | -31.4393 | 0.74 | air |  |
| 21 | 6.9839 | 0.62 | 1.497 / 81.54 | element 12 |
| 22 | -103.052 | 0.02 | air |  |
| 23 | 7.0647 | 0.22 | 1.83481 / 42.73 | element 13 |
| 24 | 3.5862 | 0.71 | 1.497 / 81.54 | element 14 |
| 25 | 11.5212 | 2.82 | air |  |
| 26 | 5.0488 | 0.67 | 1.497 / 81.54 | element 15 |
| 27 | -24.2779 | 0.2 | 1.90366 / 31.32 | element 16 |
| 28 | 4.9176 | 0.11 | air |  |
| 29 | 3.873 | 1 | 1.56867 / 58.5 | element 17, asphere |
| 30 | -5.0315 | 0.49 | air | asphere |
| 31 | infinity | 5.95 | 1.51632 / 64 |  |
| 32 | infinity | 0 | 1.51632 / 64 |  |
| 33 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 29 | -1.15195347 | 4.1590738E-06 | -7.9759801E-04 | 1.8385139E-03 | -3.73271E-03 | 3.7234697E-03 | -2.7756367E-03 | 2.419033E-03 |
| 30 | -3.6729173 | -8.8896478E-08 | -9.4290407E-04 | -1.1365123E-03 | 4.5699901E-04 | 4.4474607E-05 | 1.2328148E-05 | -6.1872238E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 29 | -1.931627E-03 | 1.1289251E-03 | -7.1096327E-04 | 5.1791254E-04 | -2.5816534E-04 | 6.7230097E-05 | -7.0580591E-06 |
| 30 | 3.7844232E-05 | -1.7144329E-05 | -6.9488377E-06 | 1.5163615E-05 | -8.9789804E-06 | 2.5042247E-06 | -2.8028124E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
