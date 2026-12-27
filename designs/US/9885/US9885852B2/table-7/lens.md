# Telephoto lens, 16 elements, 147 mm, f/2.88

- lens: US9885852B2/table-7
- source: US9885852B2
- example: Table 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 147
- f_number: 2.88
- half_field_deg: 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Converter lens device and photographing
system including the same". It has 16 elements and 4 aspheric surfaces. The focal length is 147 mm
at f/2.88, with a half field of 4.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.0268 | 2.6 | 1.7847 / 26.29 | element 1 |
| 2 | 86.6508 | 7.76 | 1.497 / 81.61 | element 2 |
| 3 | -321.6069 | 0.15 | air |  |
| 4 | 96.8154 | 5.26 | 1.43875 / 94.93 | element 3 |
| 5 | 624.2467 | 53.8789 | air |  |
| 6 | -227.2066 | 3.37 | 1.8081 / 22.76 | element 4 |
| 7 | -59.4074 | 1.6 | 1.48749 / 70.23 | element 5 |
| 8 | 30.8341 | 2.75 | 1.8 / 29.84 | element 6 |
| 9 | 39.2048 | 4.99 | air |  |
| 10 | -49.6375 | 1.5 | 1.83481 / 42.73 | element 7 |
| 11 | 458.1191 | 1.9122 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | 39.4392 | 5.76 | 1.497 / 81.61 | element 8, asphere |
| 14 | -87.6954 | 7.98 | air | asphere |
| 15 | 70.3121 | 1.5 | 1.84666 / 23.78 | element 9 |
| 16 | 32.8253 | 6.58 | 1.59282 / 68.63 | element 10 |
| 17 | -51.5148 | 0.15 | air |  |
| 18 | 129.4168 | 3.1 | 1.497 / 81.61 | element 11 |
| 19 | -94.067 | 3.8905 | air |  |
| 20 | 789.7458 | 2 | 1.92286 / 18.9 | element 12 |
| 21 | -86.5458 | 1 | 1.7432 / 49.29 | element 13 |
| 22 | 21.6608 | 16.1946 | air | asphere |
| 23 | -356.0768 | 1 | 1.62004 / 36.26 | element 14 |
| 24 | 28.8 | 2.7919 | air |  |
| 25 | 31.6086 | 9.58 | 1.8061 / 40.88 | element 15, asphere |
| 26 | -24 | 1.3 | 1.64769 / 33.79 | element 16 |
| 27 | infinity | 26.0632 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -3.1251E-06 | -3.8756E-10 | 5.5927E-11 | -1.4099E-13 |
| 14 | 0 | 1.0047E-05 | -3.039E-10 | 5.4533E-11 | -1.3296E-13 |
| 22 | -0.0326 | -2.5854E-06 | 2.4119E-09 | -7.1028E-11 | 1.4991E-13 |
| 25 | -0.7171 | 7.9298E-07 | -2.8322E-09 | 2.5344E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 147 | mm | 0.588 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.15 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
