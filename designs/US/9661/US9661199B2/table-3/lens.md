# Miniature camera lens, 3 elements, 4.7 mm, f/2.1

- lens: US9661199B2/table-3
- source: US9661199B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 2.1
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging apparatus and electronic device
which can be reduced in height". It has 3 elements and 6 aspheric surfaces. The focal length is 4.7
mm at f/2.1, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -9.55, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.41 | 0.607 | 1.63 / 23 | element 1, asphere |
| 2 | 2.32 | 0.259 | air | asphere |
| 3 | infinity | 0.188 | air | stop |
| 4 | -12.05 | 0.32 | 1.63 / 23 | element 2, asphere |
| 5 | 3.2 | 0.051 | air | asphere |
| 6 | 5.79 | 0.709 | 1.8 / 45.5 | element 3, asphere |
| 7 | -2.55 | 4.116 | air | asphere |
| 8 | infinity | 0.1 | 1.52 / 64.2 |  |
| 9 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.969 | 3.12E-03 | -3.25E-03 | -2.62E-04 | -5.79E-04 |
| 2 | -0.622 | 6.7E-03 | -4.25E-03 | 3.92E-04 | -2.38E-03 |
| 4 | -0.983 | -1.04E-01 | 4.31E-02 | -2.04E-02 | 2.74E-03 |
| 5 | 0.32 | -9.63E-02 | 3.48E-02 | -1.68E-02 | 5.42E-03 |
| 6 | -0.879 | -7.94E-03 | -1.4E-02 | 4.82E-03 | 1.96E-04 |
| 7 | 1 | 3.24E-03 | 1.17E-03 | 4.02E-04 | -6.42E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  curved image surface.
- The image surface is aspherical: radius -9.55, K 0.829, A4 6.89E-3, A6 -1.37E-3, A8 2.12E-4, A10
  -1.15E-5; only the radius is represented. The running text also gives the half angle as 36.0
  degrees; TABLE 5 says 35.0.
