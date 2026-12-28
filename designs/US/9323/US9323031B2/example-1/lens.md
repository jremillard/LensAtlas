# Wide-angle lens, 7 elements, 2.15 mm, f/2.1

- lens: US9323031B2/example-1
- source: US9323031B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.15
- f_number: 2.1
- half_field_deg: 54.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 2.15 mm at f/2.1, with a half field of
54.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1794 | 0.75 | 1.7725 / 49.6 | element 1 |
| 2 | 3.7645 | 1.1 | air |  |
| 3 | 42.9119 | 1 | 1.7433 / 49.33 | element 2, asphere |
| 4 | 2.9207 | 1.35 | air | asphere |
| 5 | 12.2269 | 2.91 | 1.95906 / 17.47 | element 3 |
| 6 | -12.2269 | 0.45 | air |  |
| 7 | 18.923 | 0.75 | 1.92286 / 20.88 | element 4 |
| 8 | 3.5033 | 0.1 | air |  |
| 9 | 4.112 | 2.87 | 1.7432 / 49.34 | element 5 |
| 10 | -4.112 | 0.1 | air |  |
| 11 | infinity | 0.92 | air | stop |
| 12 | 9.2163 | 2.38 | 1.618 / 63.33 | element 6 |
| 13 | -4.0051 | 0.1 | air |  |
| 14 | -3.3924 | 1.19 | 1.92286 / 20.88 | element 7 |
| 15 | -6.3206 | 1.93 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.20813E-02 | -1.06367E-01 | 1.944983E-01 | -1.63667E-01 | 5.985773E-02 | 7.12292E-04 | -5.580303E-03 |
| 4 | 0 | 3.099364E-02 | 1.246234E-03 | -1.25194E-01 | 3.580644E-01 | -3.427789E-01 | 6.81117E-02 | 6.961185E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -2.619656E-04 | 7.23841E-04 | -5.553937E-05 | -6.643554E-06 | -1.094144E-05 | 1.049122E-07 | 1.106608E-06 |
| 4 | -9.488326E-03 | -2.371498E-02 | 5.266366E-03 | -9.713105E-04 | 2.150511E-03 | 5.850954E-04 | -7.599919E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 7.42576E-08 | -9.431533E-08 | 9.951901E-09 | 8.259134E-11 |
| 4 | -1.337233E-04 | 1.447544E-04 | -7.712842E-06 | -4.120546E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.15 | mm | 0.0086 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
