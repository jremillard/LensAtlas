# Zoom lens, 11 elements, 5.12 to 24.43 mm, f/4 to 5.99

- lens: US8199412B2/example-3
- source: US8199412B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.12 to 24.43
- f_number: 4 to 5.99
- half_field_deg: 37.7 to 8.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.12 to 24.43 mm at f/4
to 5.99, with a half field of 37.7 to 8.62 degrees. The table gives 5 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 4 | 37.7 | 1.07 | 7.86 | 9.37 | 2.41 | 3.1 |
| 2 | 6.96 | 4.61 | 28.9 | 2.64 | 6.29 | 7.86 | 4.13 | 2.89 |
| 3 | 10.69 | 5.42 | 18.715 | 5.06 | 3.88 | 6.08 | 5.64 | 3.16 |
| 4 | 16.96 | 4.74 | 12.09 | 7.06 | 1.85 | 3.66 | 8.15 | 3.07 |
| 5 | 24.43 | 5.99 | 8.62 | 8.14 | 0.8 | 0.79 | 10.44 | 3.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.412 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 10.211 | 2.62 | air |  |
| 3 | infinity | 8.15 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.525 | 2.75 | 1.6935 / 53.21 | element 2, asphere |
| 6 | -12.193 | -0.5 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -10.918 | 0.7 | 1.8061 / 40.92 | element 3, asphere |
| 9 | 26.906 | 0.61 | air | asphere |
| 10 | -46.388 | 1.72 | 1.92286 / 20.88 | element 4 |
| 11 | -9.328 | 0.47 | 1.816 / 46.62 | element 5 |
| 12 | 300.524 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 7.032 | 2.77 | 1.497 / 81.54 | element 6, asphere |
| 15 | -14.045 | 0.2 | air | asphere |
| 16 | 13.624 | 3.59 | 1.497 / 81.54 | element 7 |
| 17 | -7.326 | 0.5 | 1.744 / 44.78 | element 8 |
| 18 | -23.826 | 0.59 | air |  |
| 19 | 15.833 | 0.5 | 1.90366 / 31.32 | element 9 |
| 20 | 4.082 | 1.97 | 1.48749 / 70.23 | element 10 |
| 21 | 4.954 | d21 | air |  |
| 22 | 15.665 | 1.9 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -42.652 | d23 | air | asphere |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.64757E-06 | -1.75719E-07 | -2.58535E-08 | -2.99503E-11 |
| 6 | 0.126 | 1.5151E-04 | -5.39429E-07 | -6.26351E-09 | -1.88376E-10 |
| 8 | 0 | 2.5796E-06 | -8.09928E-06 | 1.39945E-06 | -3.72977E-08 |
| 9 | 0 | -3.16909E-04 | 4.4057E-06 | 2.29187E-07 | 1.93619E-08 |
| 14 | 0 | -4.65776E-04 | 2.60559E-06 | -7.26532E-08 | 4.5849E-11 |
| 15 | 0 | 1.8796E-04 | 2.69455E-06 | -6.05279E-10 | 0 |
| 22 | 0 | 8.34878E-05 | 1.55562E-05 | -3.05938E-06 | 1.1836E-07 |
| 23 | 0 | 1.73085E-04 | -3.84884E-06 | -2.40611E-06 | 1.12921E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 6.96 | mm | 0.0278 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 10.69 | mm | 0.0428 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 16.96 | mm | 0.0678 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 24.43 | mm | 0.0977 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.46399): the printed height may be that of the image
  sensor, or a rounded field angle.
