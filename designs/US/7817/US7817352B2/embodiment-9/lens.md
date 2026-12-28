# Zoom lens, 8 elements, 6.74 to 19.21 mm, f/1.96 to 3.87

- lens: US7817352B2/embodiment-9
- source: US7817352B2
- example: Embodiment 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.74 to 19.21
- f_number: 1.96 to 3.87
- half_field_deg: 35.06 to 13.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 8 elements and 6 aspheric surfaces. The focal length is 6.74 to 19.21 mm at f/1.96 to 3.87, with
a half field of 35.06 to 13.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.74 | 1.96 | 35.065 | 10.2 | 2.82 | 0.58 | 0.487846 |
| 2 | 11.38 | 2.68 | 21.915 | 4.59 | 3.74 | 2.92 | 0.48777 |
| 3 | 19.21 | 3.87 | 13.24 | 1.15 | 5.23 | 6.5 | 0.472875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.14 | 0.72 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 8.483 | 1.74 | air | asphere |
| 3 | 56.891 | 1.41 | 1.9068 / 21.2 | element 2 |
| 4 | -24.955 | 1.03 | air |  |
| 5 | -10.738 | 0.6 | 1.8042 / 46.49 | element 3 |
| 6 | -200 | d6 | air |  |
| 7 | 8.042 | 1.84 | 1.497 / 81.61 | element 4, stop |
| 8 | -68.006 | 0.1 | air |  |
| 9 | 7.177 | 1.58 | 1.497 / 81.61 | element 5, asphere |
| 10 | 172.553 | 1.58 | air | asphere |
| 11 | 11.875 | 0.6 | 1.94595 / 17.98 | element 6 |
| 12 | 6.43 | 3.22 | air |  |
| 13 | 6.958 | 1.38 | 1.5927 / 35.45 | element 7 |
| 14 | 25.063 | d14 | air |  |
| 15 | -10.314 | 1.2 | 1.694 / 56.3 | element 8, asphere |
| 16 | -100 | d16 | air | asphere |
| 17 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 18 | infinity | 0.64 | air |  |
| 19 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.98461E-04 | -2.03601E-05 | 7.01097E-07 | -1.03245E-08 | 5.90908E-11 |
| 2 | 0 | 3.8714E-04 | -1.30231E-05 | -1.46782E-07 | 3.28872E-08 | -5.5636E-10 |
| 9 | 0 | -3.14332E-04 | 2.43375E-08 | -1.12574E-06 | 1.85915E-08 | 0 |
| 10 | 0 | 3.04348E-04 | -5.47777E-06 | -5.02203E-07 | 1.54264E-08 | 0 |
| 15 | 0 | -7.06471E-03 | 9.93684E-05 | -7.12983E-06 | 1.49799E-06 | -7.81775E-08 |
| 16 | 0 | -5.5929E-03 | 2.40927E-04 | -1.0351E-05 | 5.98947E-07 | -1.89781E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.74 | mm | 0.027 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 11.38 | mm | 0.0455 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 19.21 | mm | 0.0768 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms, stop.
