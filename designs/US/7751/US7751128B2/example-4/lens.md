# Wide-angle lens, 3 elements, 1.75 mm, f/2.8

- lens: US7751128B2/example-4
- source: US7751128B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.75
- f_number: 2.8
- half_field_deg: 59.08
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle lens". It has 3 elements
and 4 aspheric surfaces. The focal length is 1.75 mm at f/2.8, with a half field of 59.08 degrees.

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
- Half field: 59.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.022 | 0.9 | 1.56384 / 60.31 | element 1 |
| 2 | 2.43 | 2.57 | air |  |
| 3 | -7.891 | 2.49 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -2.422 | 0.95 | air | asphere |
| 5 | infinity | 1.13 | air | stop |
| 6 | -7.096 | 1.23 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -1.678 | 1.5 | air | asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 9 | infinity | 1.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.83284582269E-03 | -1.50309906163E-03 | -3.82672855462E-05 | -1.22661405434E-05 |
| 4 | 0 | 3.18548919457E-02 | -8.38462795765E-03 | 1.85086078788E-03 | -1.24996557582E-04 |
| 6 | 0 | -1.49201913318E-02 | 3.49996648698E-02 | 1.86898701976E-02 | -8.97501174907E-03 |
| 7 | 0 | 2.43609118166E-02 | 2.23380973414E-02 | -8.44594945275E-03 | 8.67068171877E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.75 | mm | 0.007 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.08 deg | 2.25 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
