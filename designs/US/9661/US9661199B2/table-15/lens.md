# Camera lens, 4 elements, 36.5 mm, f/1.6

- lens: US9661199B2/table-15
- source: US9661199B2
- example: Table 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.5
- f_number: 1.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY CORPORATION from the patent "Imaging apparatus and electronic device which can
be reduced in height". It has 4 elements and 8 aspheric surfaces. The focal length is 36.5 mm at
f/1.6, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -75.73349, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.72 | 3.939 | 1.8 / 45.5 | element 1, asphere |
| 2 | 58.37 | 0.05 | air | asphere |
| 3 | 19.71 | 1.7 | 1.63 / 23 | element 2, asphere |
| 4 | 13.23 | 4.138 | air | asphere |
| 5 | infinity | 3.529 | air | stop |
| 6 | -72.43 | 3.189 | 1.63 / 23 | element 3, asphere |
| 7 | 41.38 | 1.321 | air | asphere |
| 8 | 173.3 | 5.133 | 1.8 / 45.5 | element 4, asphere |
| 9 | -21.66 | 23.06 | air | asphere |
| 10 | infinity | 0.7 | 1.52 / 64.2 |  |
| 11 | infinity | 3.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.0593 | 8.62E-06 | -1.8E-08 | 4.38E-10 | -1.46E-13 |
| 2 | 1 | 1.54E-05 | 2.02E-08 | -4.98E-10 | 1.28E-12 |
| 3 | -1 | -8.24E-05 | 1.08E-06 | -8.4E-09 | 2.4E-11 |
| 4 | -0.435 | -1.12E-04 | 1.25E-06 | -9.03E-09 | 2.96E-11 |
| 6 | 1 | -1.85E-04 | 6.47E-07 | -2.38E-09 | -6.57E-12 |
| 7 | -1 | -1.41E-04 | 7.37E-07 | -2.21E-09 | 2.35E-12 |
| 8 | 1 | -6.67E-06 | -1.01E-07 | 9.52E-10 | -2.29E-12 |
| 9 | 0.8 | 7.72E-06 | 6.27E-08 | -3.29E-10 | 2.55E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.5 | mm | 0.146 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  curved image surface.
- The image surface is aspherical: radius -75.73349, K 5.446, A4 9.40E-6, higher terms 0; only the
  radius is represented.
