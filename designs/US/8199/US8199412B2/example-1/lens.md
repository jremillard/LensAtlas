# Zoom lens, 11 elements, 5.13 to 24.42 mm, f/4 to 5.98

- lens: US8199412B2/example-1
- source: US8199412B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 24.42
- f_number: 4 to 5.98
- half_field_deg: 37.65 to 8.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.13 to 24.42 mm at f/4
to 5.98, with a half field of 37.65 to 8.62 degrees. The table gives 5 positions.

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
| 1 | 5.13 | 4 | 37.65 | 1.05 | 7.5 | 9.01 | 2.4 | 3.05 |
| 2 | 6.98 | 4.57 | 28.74 | 2.64 | 5.91 | 7.63 | 3.87 | 2.96 |
| 3 | 10.7 | 5.35 | 18.69 | 4.94 | 3.62 | 5.96 | 5.29 | 3.22 |
| 4 | 16.98 | 4.72 | 12.075 | 6.79 | 1.74 | 3.58 | 7.83 | 3.05 |
| 5 | 24.42 | 5.98 | 8.625 | 7.78 | 0.79 | 0.79 | 10.04 | 3.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.268 | 0.68 | 2.00069 / 25.46 | element 1 |
| 2 | 10.041 | 2.56 | air |  |
| 3 | infinity | 8.05 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.697 | 2.69 | 1.6935 / 53.21 | element 2, asphere |
| 6 | -11.939 | -0.49 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -12.054 | 0.68 | 1.8061 / 40.92 | element 3, asphere |
| 9 | 33.144 | 0.6 | air | asphere |
| 10 | -23.549 | 1.68 | 1.92286 / 20.88 | element 4 |
| 11 | -8.026 | 0.47 | 1.816 / 46.62 | element 5 |
| 12 | 292.962 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 6.573 | 2.75 | 1.497 / 81.54 | element 6, asphere |
| 15 | -15.251 | 0.2 | air | asphere |
| 16 | 16.049 | 3.86 | 1.497 / 81.54 | element 7 |
| 17 | -5.608 | 0.49 | 1.72916 / 54.68 | element 8 |
| 18 | -91.909 | 0.58 | air |  |
| 19 | 8.366 | 0.49 | 2.00069 / 25.46 | element 9 |
| 20 | 4.072 | 1.92 | 1.58913 / 61.14 | element 10 |
| 21 | 4.667 | d21 | air |  |
| 22 | 14.08 | 1.79 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -87.113 | d23 | air | asphere |
| 24 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.49 | air |  |
| 26 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.30296E-05 | -1.72516E-07 | -4.57973E-08 | -3.65013E-11 |
| 6 | 0.086 | 1.58156E-04 | -6.04002E-07 | -2.35725E-08 | -1.70443E-10 |
| 8 | 0 | -8.39738E-05 | -8.3907E-06 | 1.61015E-06 | -7.56838E-08 |
| 9 | 0 | -3.54978E-04 | 4.67756E-06 | 7.65112E-07 | -8.00342E-08 |
| 14 | 0 | -4.36499E-04 | 5.54224E-06 | -1.82664E-07 | 2.19117E-09 |
| 15 | 0 | 9.50329E-05 | 6.87659E-06 | -7.97347E-08 | 0 |
| 22 | 0 | -5.9864E-05 | 1.80063E-05 | -4.7854E-06 | 1.9782E-07 |
| 23 | 0 | 1.21699E-05 | -4.87808E-06 | -3.87705E-06 | 1.8399E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.65 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 6.98 | mm | 0.0279 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 10.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 16.98 | mm | 0.0679 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 24.42 | mm | 0.0977 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.45951): the printed height may be that of the image
  sensor, or a rounded field angle.
