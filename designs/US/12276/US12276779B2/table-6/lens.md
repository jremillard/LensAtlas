# Wide-angle lens, 8 elements, 2.867 mm, f/2

- lens: US12276779B2/table-6
- source: US12276779B2
- example: Table 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.867
- f_number: 2
- half_field_deg: 83
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Wide-angle lens,
camera module and camera". It has 8 elements and 4 aspheric surfaces. The focal length is 2.867 mm
at f/2, with a half field of 83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.188139 | 0.595676 | 1.743 / 49.24 | element 1 |
| 2 | 2.497203 | 2.087965 | air |  |
| 3 | 29.912433 | 0.507404 | 1.693 / 53.2 | element 2, asphere |
| 4 | 5.13646 | 0.572831 | air | asphere |
| 5 | 7.535142 | 1.443528 | 1.851 / 40.1 | element 3 |
| 6 | 6.145891 | 0.668986 | air |  |
| 7 | infinity | 0.137881 | air | stop in the patent, stop |
| 8 | 31.690277 | 0.79915 | 1.851 / 40.1 | 7 in the patent, element 4 |
| 9 | -5.903793 | 0.698934 | air | 8 in the patent |
| 10 | -28.701839 | 1.159661 | 1.623 / 56.95 | 9 in the patent, element 5 |
| 11 | -4.181023 | 0.199448 | air | 10 in the patent |
| 12 | 9.974187 | 2.244214 | 1.618 / 63.41 | 11 in the patent, element 6 |
| 13 | -3.164572 | 0.448927 | 1.74 / 28.29 | 12 in the patent, element 7 |
| 14 | 6.317043 | 0.621246 | air | 13 in the patent |
| 15 | 6.65193 | 2.082304 | 1.497 / 81.56 | 14 in the patent, element 8, asphere |
| 16 | -7.665571 | 0.953293 | air | 15 in the patent, asphere |
| 17 | infinity | 0.5 | 1.517 / 64.21 | 16 in the patent |
| 18 | infinity | 2.281574 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.049878E-02 | -1.97375E-03 | 1.016378E-04 | -2.980398E-06 |
| 4 | 0 | 1.633213E-02 | -1.492121E-03 | -1.203E-04 | 2.163429E-05 |
| 15 | 0 | -6.703593E-04 | 4.079467E-05 | -9.749596E-07 | 2.555632E-08 |
| 16 | 0 | 1.554856E-03 | -1.073089E-06 | 3.37772E-06 | -1.218454E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.867 | mm | 0.0115 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
