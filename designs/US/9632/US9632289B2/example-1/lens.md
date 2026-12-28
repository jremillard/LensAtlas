# Camera lens, 14 elements, 51.52 mm, f/2.88

- lens: US9632289B2/example-1
- source: US9632289B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.52
- f_number: 2.88
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 14 elements and 3 aspheric surfaces. The focal length is 51.52 mm at f/2.88, with a half field
of 15.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 794.4933 | 1.26 | 1.84666 / 23.78 | element 1 |
| 2 | 26.042 | 4.85 | 1.59522 / 67.74 | element 2 |
| 3 | -60.5422 | 0.1 | air |  |
| 4 | 23.5562 | 3.95 | 1.7433 / 49.33 | element 3, asphere |
| 5 | -500.9101 | 1.6 | air |  |
| 6 | -105.5377 | 1.1 | 1.73077 / 40.5 | element 4, asphere |
| 7 | 19.2398 | 2.56 | air | asphere |
| 8 | -46.3896 | 1.01 | 1.5168 / 64.2 | element 5 |
| 9 | 23.645 | 2.32 | 1.84666 / 23.78 | element 6 |
| 10 | 64.7859 | 9.1 | air |  |
| 11 | 67.7469 | 2.95 | 1.92286 / 20.88 | element 7 |
| 12 | -67.7469 | 2.67 | air |  |
| 13 | infinity | 12.68 | air | stop |
| 14 | -32.323 | 1.02 | 1.74077 / 27.79 | element 8 |
| 15 | 32.323 | 4.55 | 1.59522 / 67.74 | element 9 |
| 16 | -27.4119 | 0.11 | air |  |
| 17 | 74.8635 | 2.92 | 1.618 / 63.33 | element 10 |
| 18 | -74.8635 | 1.52 | air |  |
| 19 | 37.2563 | 3.07 | 1.72916 / 54.68 | element 11 |
| 20 | -674.5448 | 1.85 | air |  |
| 21 | -126.2001 | 1.01 | 1.69895 / 30.13 | element 12 |
| 22 | 25.3759 | 2.75 | air |  |
| 23 | -47.2254 | 1.33 | 1.51742 / 52.43 | element 13 |
| 24 | infinity | 1.48 | air |  |
| 25 | 297.4201 | 2.58 | 1.67003 / 47.23 | element 14 |
| 26 | -68.6822 | 1 | air |  |
| 27 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 28 | infinity | 22.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.9975218E-05 | 6.2378398E-07 | -6.7539764E-07 | -1.4423201E-08 | 7.9012377E-10 | 1.3838857E-10 | 2.1167277E-11 |
| 6 | 0 | 0 | 4.1237569E-05 | 0 | -5.6417743E-07 | 0 | 3.6088348E-09 | 0 |
| 7 | 0 | -1.7101547E-05 | 3.8413905E-05 | -6.373894E-07 | -2.2519977E-07 | -2.8870262E-08 | -1.5872068E-09 | 8.7049597E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|
| 4 | 4.3025158E-13 | -1.6841831E-14 | -2.1109002E-14 | -2.4650413E-15 | -5.8476062E-17 | 2.9617348E-17 |
| 6 | -8.8306165E-12 | 0 | 0 | 0 | 0 | 0 |
| 7 | 4.6685223E-11 | 5.4433814E-12 | -1.0209216E-13 | -5.536815E-14 | -1.2829288E-14 | 1.29655E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.52 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
