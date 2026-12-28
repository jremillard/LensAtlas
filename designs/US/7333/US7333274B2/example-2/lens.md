# Zoom lens, 8 elements, 6.036 to 17.569 mm, f/1.84 to 2.25

- lens: US7333274B2/example-2
- source: US7333274B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.036 to 17.569
- f_number: 1.84 to 2.25
- half_field_deg: 37.98 to 14.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image taking apparatus equipped with a zoom
lens system". It has 8 elements and 4 aspheric surfaces. The focal length is 6.036 to 17.569 mm at
f/1.84 to 2.25, with a half field of 37.98 to 14.02 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.036 | 1.84 | 37.98 | 1 | 14.72 | 4 | 2.4 |
| 2 | 10.036 | 2.01 | 24.01 | 7.78 | 6.6 | 4.41 | 3.95 |
| 3 | 17.569 | 2.25 | 14.02 | 16.27 | 1.48 | 6.92 | 5.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.743 | 4.8 | 1.497 / 81.54 | element 1 |
| 2 | 237.149 | d2 | air |  |
| 3 | 29.187 | 1.4 | 2.0033 / 28.27 | element 2 |
| 4 | 7.467 | 3.91 | air |  |
| 5 | -32.614 | 1.3 | 1.7725 / 49.6 | element 3 |
| 6 | 16.61 | 0.34 | air |  |
| 7 | 14.576 | 2.6 | 1.92286 / 20.88 | element 4 |
| 8 | -202.956 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 11.593 | 3 | 1.8061 / 40.73 | element 5, asphere |
| 11 | -35.595 | 0.3 | air | asphere |
| 12 | 9.122 | 3.3 | 1.7725 / 49.6 | element 6 |
| 13 | -19.178 | 0.86 | 1.92286 / 20.88 | element 7 |
| 14 | 5.461 | d14 | air |  |
| 15 | 12.339 | 3 | 1.81474 / 37.03 | element 8, asphere |
| 16 | -78.327 | d16 | air | asphere |
| 17 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.6 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.745 | -7.12068E-05 | -2.50846E-07 | -9.36369E-08 | 0 |
| 11 | -6.961 | -4.69818E-05 | -9.69203E-07 | -7.71201E-08 | 0 |
| 15 | 2.346 | -1.80684E-04 | -4.97044E-06 | 1.8491E-07 | -4.67999E-09 |
| 16 | -50 | 5.6725E-05 | 7.71481E-07 | 1.45774E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.036 | mm | 0.0241 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.036 | mm | 0.0401 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.569 | mm | 0.0703 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
