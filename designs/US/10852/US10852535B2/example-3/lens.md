# Zoom lens, 14 elements, 22.42 to 47.07 mm, f/2.05 to 3.22

- lens: US10852535B2/example-3
- source: US10852535B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 22.42 to 47.07
- f_number: 2.05 to 3.22
- half_field_deg: 37.3 to 19.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It has 14
elements and 4 aspheric surfaces. The focal length is 22.42 to 47.07 mm at f/2.05 to 3.22, with a
half field of 37.3 to 19.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.42 | 2.05 | 37.3 | 28.31 | 32.46 | 12.66 | 13.65 | 0.5 |
| 2 | 47.07 | 3.22 | 19.6 | 6.74 | 1.85 | 1.59 | 39.14 | 38.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.8543 | 5.4 | 1.491 / 57.58 | element 1, asphere |
| 2 | -91.5913 | 1.5002 | air | asphere |
| 3 | 187.3568 | 2.6626 | 1.6993 / 51.11 | element 2 |
| 4 | 31.3583 | 16.0871 | air |  |
| 5 | -76.1939 | 1.6495 | 1.497 / 81.61 | element 3 |
| 6 | 90.6936 | d6 | air |  |
| 7 | -623.567 | 3.0094 | 1.5927 / 35.31 | element 4 |
| 8 | 234.2998 | 4.8231 | 1.79952 / 42.24 | element 5 |
| 9 | -157.3778 | 0.2997 | air |  |
| 10 | 86.89 | 4.2023 | 1.834 / 37.16 | element 6 |
| 11 | 1187.0706 | d11 | air |  |
| 12 | 88.9944 | 4.9804 | 1.651 / 56.24 | element 7 |
| 13 | -107.6741 | 1.3491 | 1.8 / 29.84 | element 8 |
| 14 | 377.3119 | d14 | air |  |
| 15 | 70.24 | 4.0253 | 1.57135 / 52.95 | element 9 |
| 16 | -185.5424 | d16 | air |  |
| 17 | 150.7223 | 1.5 | 1.8061 / 40.88 | element 10, asphere |
| 18 | 44.5626 | 5.9329 | air | asphere |
| 19 | -24.4333 | 1.5655 | 1.72151 / 29.23 | element 11 |
| 20 | 41.3753 | 8.0139 | 1.497 / 81.61 | element 12 |
| 21 | -33.1564 | 0.2991 | air |  |
| 22 | 141.0514 | 8.7428 | 1.5927 / 35.31 | element 13 |
| 23 | -36.0156 | d23 | air |  |
| 24 | 101.7173 | 6.257 | 1.497 / 81.61 | element 14 |
| 25 | -88.0449 | 16.8 | air |  |
| 26 | infinity | 35.54 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.027 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.1271449 | -5.2066671E-05 | 2.0837597E-05 | -6.8781461E-07 | 6.5879516E-09 | 8.7884315E-11 | -1.6907823E-12 | 0 |
| 2 | -9.5150005 | -5.4765446E-05 | 1.9900794E-05 | -6.976588E-07 | 6.1544108E-09 | 1.1446136E-10 | -2.0639924E-12 | 0 |
| 17 | 0 | 0 | 3.5313538E-07 | 0 | -1.1401863E-07 | 0 | 4.5688395E-10 | -7.9325572E-13 |
| 18 | 0 | 0 | 5.42494E-06 | 0 | -1.1945183E-07 | 0 | 4.586812E-10 | -8.8476257E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.42 | mm | 0.0897 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 40.3 | mm | 0.161 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 47.07 | mm | 0.188 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 40.3 | mm | 0.161 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
