# Zoom lens, 11 elements, 5.13 to 24.41 mm, f/4 to 5.98

- lens: US8199412B2/example-2
- source: US8199412B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 24.41
- f_number: 4 to 5.98
- half_field_deg: 37.66 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.13 to 24.41 mm at f/4
to 5.98, with a half field of 37.66 to 8.6 degrees. The table gives 5 positions.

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
| 1 | 5.13 | 4 | 37.66 | 1.07 | 7.82 | 9.33 | 2.41 | 3.08 |
| 2 | 6.98 | 4.64 | 28.96 | 2.6 | 6.29 | 7.76 | 4.15 | 2.9 |
| 3 | 10.69 | 5.42 | 18.795 | 5.02 | 3.88 | 6.02 | 5.56 | 3.23 |
| 4 | 16.97 | 4.71 | 12.075 | 7.09 | 1.78 | 3.73 | 8.04 | 3.05 |
| 5 | 24.41 | 5.98 | 8.6 | 8.11 | 0.79 | 0.79 | 10.38 | 3.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.367 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 10.211 | 2.62 | air |  |
| 3 | infinity | 8.15 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.133 | 2.75 | 1.6935 / 53.21 | element 2, asphere |
| 6 | -12.328 | -0.5 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -13.044 | 0.7 | 1.8061 / 40.92 | element 3, asphere |
| 9 | 27.069 | 0.61 | air | asphere |
| 10 | -25.28 | 1.72 | 1.92286 / 20.88 | element 4 |
| 11 | -8.311 | 0.48 | 1.816 / 46.62 | element 5 |
| 12 | 45349.404 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 7.124 | 2.82 | 1.497 / 81.54 | element 6, asphere |
| 15 | -12.115 | 0.2 | air | asphere |
| 16 | 15.022 | 3.68 | 1.497 / 81.54 | element 7 |
| 17 | -11.056 | 0.5 | 1.72916 / 54.68 | element 8 |
| 18 | 39.806 | 0.59 | air |  |
| 19 | 9.681 | 0.5 | 2.00069 / 25.46 | element 9 |
| 20 | 4.151 | 1.96 | 1.58913 / 61.14 | element 10 |
| 21 | 5.15 | d21 | air |  |
| 22 | 13.625 | 1.89 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -58.989 | d23 | air | asphere |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.22163E-05 | -2.34407E-07 | -4.06884E-08 | -2.99503E-11 |
| 6 | 0.14 | 1.4627E-04 | -6.27948E-07 | -2.03499E-08 | -1.52656E-10 |
| 8 | 0 | -1.88973E-04 | -6.18139E-06 | 1.82271E-06 | -9.11203E-08 |
| 9 | 0 | -4.30157E-04 | 4.38462E-06 | 1.43704E-06 | -1.22668E-07 |
| 14 | 0 | -4.86418E-04 | 7.93842E-07 | -4.63155E-08 | -8.65107E-10 |
| 15 | 0 | 1.90414E-04 | 2.21763E-06 | 1.49314E-08 | 0 |
| 22 | 0 | 8.40704E-05 | 1.56758E-05 | -3.92428E-06 | 1.49197E-07 |
| 23 | 0 | 2.40464E-04 | -3.02607E-06 | -3.51649E-06 | 1.51937E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.66 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 6.98 | mm | 0.0279 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 10.69 | mm | 0.0428 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 16.97 | mm | 0.0679 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 24.41 | mm | 0.0976 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.45717): the printed height may be that of the image
  sensor, or a rounded field angle.
