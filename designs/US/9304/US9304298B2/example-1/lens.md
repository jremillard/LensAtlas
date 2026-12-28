# Zoom lens, 10 elements, 3.91 to 18.8 mm, f/4.01 to 5.85

- lens: US9304298B2/example-1
- source: US9304298B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.91 to 18.8
- f_number: 4.01 to 5.85
- half_field_deg: 44.78 to 11.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 13 aspheric surfaces. The focal length is 3.91 to 18.8 mm at f/4.01 to
5.85, with a half field of 44.78 to 11.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.91 | 4.01 | 44.785 | 0.5 | 9.26 | 5.76 | 1.68 | 1.44 |
| 2 | 8.54 | 5.09 | 23.72 | 4.11 | 5.65 | 2.26 | 3.14 | 3.48 |
| 3 | 18.8 | 5.85 | 11.04 | 8.76 | 1 | 0.9 | 4.36 | 3.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5868.194 | 0.5 | 2.001 / 29.13 | element 1 |
| 2 | 9.944 | 2.15 | air |  |
| 3 | infinity | 8.1 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 11.221 | 2.85 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -11.727 | d6 | air | asphere |
| 7 | -29.21 | 0.5 | 1.7703 / 47.4 | element 3, asphere |
| 8 | 4.583 | 1.25 | air | asphere |
| 9 | -40.857 | 0.6 | 1.6968 / 55.53 | element 4 |
| 10 | 11.727 | 0.2 | air |  |
| 11 | 7.066 | 1.38 | 1.80486 / 24.74 | element 5, asphere |
| 12 | 224.805 | d12 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 5.477 | 2.81 | 1.61881 / 63.85 | element 6, asphere |
| 15 | -13.884 | 1.98 | air | asphere |
| 16 | 13.769 | 0.4 | 2.001 / 29.13 | element 7 |
| 17 | 3.058 | 2.95 | 1.5067 / 70.48 | element 8 |
| 18 | -27.236 | d18 | air | asphere |
| 19 | -19.053 | 0.6 | 1.53071 / 55.69 | element 9, asphere |
| 20 | 5.481 | d20 | air | asphere |
| 21 | 12.24 | 2.9 | 1.53071 / 55.69 | element 10, asphere |
| 22 | -9.81 | 0.6 | air | asphere |
| 23 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 24 | infinity | 2.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.33845E-04 | -4.38033E-06 | 1.74779E-07 | -3.45325E-09 |
| 6 | 0 | 1.78647E-04 | -3.90166E-06 | 1.64975E-07 | -3.15774E-09 |
| 7 | 0 | 9.30133E-04 | -7.5514E-05 | -8.82412E-07 | 9.03479E-08 |
| 8 | 0 | -9.10768E-04 | 5.68096E-05 | -6.37103E-06 | -5.42047E-07 |
| 11 | 0 | -2.15456E-03 | 7.25939E-05 | 9.43097E-06 | -3.99105E-07 |
| 12 | 0 | -1.12076E-03 | 7.36307E-06 | 7.46212E-06 | 0 |
| 14 | 0 | -5.52046E-04 | -1.13281E-05 | 0 | 0 |
| 15 | 0 | 8.27756E-04 | -1.59393E-05 | 7.53204E-07 | 0 |
| 18 | 0 | -1.13944E-03 | 5.39936E-05 | -1.12183E-05 | 0 |
| 19 | 0 | -2.80342E-03 | 2.05341E-04 | 0 | 0 |
| 20 | 0 | -2.22654E-03 | 1.32701E-04 | 0 | 0 |
| 21 | 0 | -6.73442E-05 | 0 | 0 | 0 |
| 22 | 0 | -1.11186E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.91 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.785 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.54 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.72 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18.8 | mm | 0.0752 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.04 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
