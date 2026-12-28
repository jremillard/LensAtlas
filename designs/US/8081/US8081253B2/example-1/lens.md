# Zoom lens, 7 elements, 4.75 to 16.62 mm, f/2.88 to 5.85

- lens: US8081253B2/example-1
- source: US8081253B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.62
- f_number: 2.88 to 5.85
- half_field_deg: 39.41 to 11.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.62 mm at
f/2.88 to 5.85, with a half field of 39.41 to 11.96 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.88 | 39.41 | 13.33 | 2.3 | 3.58 |
| 2 | 7.51 | 3.53 | 25.735 | 6.87 | 4.92 | 3.64 |
| 3 | 16.62 | 5.85 | 11.965 | 1.2 | 14.45 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.515 | 0.8 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 7 | 2.03 | air | asphere |
| 3 | 9.346 | 1.28 | 1.92286 / 18.9 | element 2 |
| 4 | 16.817 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 4.597 | 1.74 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -10.331 | 0.1 | air | asphere |
| 8 | 7.257 | 1.06 | 1.804 / 46.57 | element 4 |
| 9 | 13.104 | 0.5 | 1.80518 / 25.42 | element 5 |
| 10 | 3.117 | d10 | air |  |
| 11 | -10 | 0.8 | 1.52542 / 55.78 | element 6 |
| 12 | -15.879 | 0.1 | air |  |
| 13 | -61.608 | 1.61 | 1.52542 / 55.78 | element 7 |
| 14 | -7.052 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.28825E-03 | -2.87635E-05 | 1.43822E-08 | 5.28531E-09 |
| 2 | 0.968 | 7.51526E-04 | 1.29461E-05 | -2.77211E-06 | -7.8886E-11 |
| 6 | -2.315 | 6.32399E-04 | -7.60844E-05 | -1.44293E-05 | -2.09939E-06 |
| 7 | 0 | -3.7145E-04 | -1.28789E-05 | -3.03992E-05 | 0 |
| 14 | -3.36 | -3.71759E-04 | 4.76797E-06 | -1.08593E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.41 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.51 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 16.62 | mm | 0.0665 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
