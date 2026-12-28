# Zoom lens, 6 elements, 8.16 to 23.55 mm, f/2.85 to 5.12

- lens: US8199412B2/example-7
- source: US8199412B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.16 to 23.55
- f_number: 2.85 to 5.12
- half_field_deg: 30.27 to 10.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 4 aspheric surfaces. The focal length is 8.16 to 23.55 mm at
f/2.85 to 5.12, with a half field of 30.27 to 10.72 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 2.85 | 30.265 | 18.84 | 8.02 | 4.22 |
| 2 | 9.71 | 3.08 | 25.62 | 14.95 | 9.83 | 4.07 |
| 3 | 12.9 | 3.49 | 19.475 | 9.16 | 12.51 | 4.56 |
| 4 | 16.95 | 4.12 | 14.875 | 5.74 | 17.28 | 4.02 |
| 5 | 23.55 | 5.12 | 10.72 | 2.58 | 24.39 | 3.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 490.066 | 1.2 | 1.7433 / 49.33 | element 1 |
| 2 | 6.604 | 1.85 | air | asphere |
| 3 | 11.103 | 2.63 | 1.90366 / 31.31 | element 2 |
| 4 | 29.029 | d4 | air |  |
| 5 | infinity | 0.68 | air | stop |
| 6 | 9.567 | 2.91 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -19.577 | 0.5 | air | asphere |
| 8 | 8.957 | 0.7 | 1.72825 / 28.46 | element 4 |
| 9 | 3.817 | 1.5 | 1.816 / 46.62 | element 5 |
| 10 | 4.917 | d10 | air |  |
| 11 | 16.687 | 1.65 | 1.58313 / 59.46 | element 6 |
| 12 | -117.694 | d12 | air | asphere |
| 13 | infinity | 0.86 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.666 | -2.15412E-05 | 3.82323E-06 | -1.33754E-07 | 1.57468E-09 |
| 6 | 0 | -3.29456E-04 | -6.21006E-06 | -2.43365E-07 | -5.51107E-09 |
| 7 | 0 | -1.03232E-04 | -5.07309E-06 | -2.79815E-07 | -6.90727E-10 |
| 12 | 0 | 1.13575E-04 | -4.19182E-06 | 7.3337E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.265 deg, position 1 | 4.54 | mm | 0.0908 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.71 | mm | 0.0388 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | TABLE-US-00007 or the text next to it |
| f_4 | focal length | position 4 | 16.95 | mm | 0.0678 | printed | TABLE-US-00007 or the text next to it |
| f_5 | focal length | position 5 | 23.55 | mm | 0.0942 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
