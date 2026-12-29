# Wide-angle lens, 17 elements, 10 mm, f/1.94

- lens: US9664884B2/example-2
- source: US9664884B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.94
- half_field_deg: 51.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 17 elements and 6 aspheric surfaces. The focal length is 10 mm at f/1.94,
with a half field of 51.3 degrees.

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
- Half field: 51.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.275 | 6.41 | 1.491 / 57.56 | element 1, asphere |
| 2 | -276.344 | 1.57 | air | asphere |
| 3 | 88.102 | 5.42 | 1.491 / 57.56 | element 2, asphere |
| 4 | 99.424 | 10.84 | air | asphere |
| 5 | 1160.204 | 2.47 | 1.79952 / 42.22 | element 3 |
| 6 | 26.304 | 19.97 | air |  |
| 7 | -66.469 | 2.69 | 1.58913 / 61.14 | element 4 |
| 8 | 61.077 | 5.29 | air |  |
| 9 | 256.911 | 8.89 | 1.56732 / 42.82 | element 5 |
| 10 | -39.362 | 2 | 1.58913 / 61.14 | element 6 |
| 11 | -442.745 | 13.82 | air |  |
| 12 | 83.87 | 7.89 | 1.804 / 46.58 | element 7 |
| 13 | -92.422 | 17.62 | air |  |
| 14 | 96.265 | 4.97 | 1.8061 / 33.27 | element 8 |
| 15 | 958.487 | 1.69 | air |  |
| 16 | -62.914 | 1.75 | 1.801 / 34.97 | element 9 |
| 17 | -213.964 | 21.59 | air |  |
| 18 | 40.936 | 5.15 | 1.497 / 81.54 | element 10 |
| 19 | -495.641 | 8.06 | air |  |
| 20 | 68.808 | 2.27 | 1.8061 / 40.92 | element 11, asphere |
| 21 | 23.273 | 2.07 | air | asphere |
| 22 | 35.368 | 9.21 | 1.497 / 81.54 | element 12 |
| 23 | -14.852 | 1.97 | 1.804 / 46.58 | element 13 |
| 24 | -69.125 | 0.99 | air |  |
| 25 | -113.858 | 2.48 | 1.804 / 46.58 | element 14 |
| 26 | 41.049 | 6.03 | 1.497 / 81.54 | element 15 |
| 27 | -48.909 | 0.3 | air |  |
| 28 | 84.972 | 7.95 | 1.497 / 81.54 | element 16 |
| 29 | -33.154 | 0.3 | air |  |
| 30 | 165.433 | 5.92 | 1.57099 / 50.8 | element 17 |
| 31 | -64.996 | 17.24 | air |  |
| 32 | infinity | 24.66 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.006269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.110279 | 1.2599713E-18 | 2.6833652E-05 | 3.8491015E-06 | -5.558713E-07 | 2.9831934E-08 | -8.5914503E-10 | 1.2695541E-11 |
| 2 | 19.37705 | -1.4915179E-17 | 4.5179764E-05 | 4.1300139E-06 | -4.7748255E-07 | 1.0792618E-08 | -8.8147359E-11 | 1.494153E-11 |
| 3 | 0.9234933 | 8.4586941E-20 | 3.2153415E-05 | 2.9643847E-06 | -2.8514935E-07 | -7.9321191E-09 | 8.8250375E-10 | 4.2855178E-12 |
| 4 | 8.9174038 | -4.2796273E-20 | 2.2044009E-05 | 4.7948047E-07 | -6.6554511E-08 | -8.6984369E-09 | 5.3498973E-10 | 2.2389406E-11 |
| 20 | 0 | 0 | -3.0909288E-06 | 0 | -6.4325207E-09 | 0 | 2.3215947E-10 | 0 |
| 21 | 0 | 0 | -6.8980602E-06 | 0 | -2.7739425E-08 | 0 | 2.1168539E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.9314578E-15 | -4.1895024E-15 | 9.6478444E-17 | -1.0687711E-18 | 4.6917128E-21 | 1.3092801E-23 | -1.691592E-25 |
| 2 | -6.3040351E-13 | 2.8323249E-16 | 3.3625822E-16 | -2.2505823E-18 | -1.0043948E-19 | 1.0035733E-21 | 1.3907457E-23 |
| 3 | -1.3715922E-12 | 9.6404206E-15 | 1.1434322E-15 | -1.593865E-17 | -4.8733654E-19 | 8.9193543E-21 | 8.3369632E-23 |
| 4 | -1.6015022E-12 | -2.1607517E-14 | 2.2234094E-15 | 4.4523777E-18 | -1.4810549E-18 | 4.7923491E-21 | 3.8427065E-22 |
| 20 | -5.1544956E-14 | 0 | -1.1543266E-15 | 0 | -2.4717332E-21 | 0 | 1.2647771E-24 |
| 21 | 4.3715471E-14 | 0 | -1.648307E-15 | 0 | -2.9415705E-18 | 0 | 9.0805299E-26 |

| surface | A17 | A18 |
|---|---|---|
| 1 | 4.4287842E-28 | 0 |
| 2 | -1.7373829E-25 | 0 |
| 3 | -1.7713772E-24 | 0 |
| 4 | -2.1633447E-24 | 0 |
| 20 | 0 | 5.4303055E-30 |
| 21 | 0 | -1.4736448E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
