# Miniature camera lens, 6 elements, 6.758 mm, f/2.2

- lens: US9291798B2/example-6
- source: US9291798B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.758
- f_number: 2.2
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 6.758 mm at f/2.2, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop |
| 2 | 3.874 | 1.352 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -11.427 | 0.04 | air | asphere |
| 4 | 17.916 | 0.5 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 4.274 | 0.625 | air | asphere |
| 6 | 22.712 | 0.768 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -31.806 | 0.476 | air | asphere |
| 8 | -3.954 | 1.494 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -1.962 | 0.053 | air | asphere |
| 10 | 12.215 | 0.727 | 1.6349 / 23.97 | element 5, asphere |
| 11 | 5.349 | 0.51 | air | asphere |
| 12 | 6.465 | 1.058 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.364 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.564 / 51.3 |  |
| 15 | infinity | 0.824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.317E-03 | -9.068E-05 | -1.295E-04 | -5.232E-05 | 0 | 0 | 0 |
| 3 | 0 | 9.839E-03 | -5.052E-03 | -7.66E-04 | 2.202E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.327E-03 | 1.926E-03 | -2.834E-03 | 5.079E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.46E-02 | 6.903E-03 | -2.194E-03 | 2.788E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.662E-02 | 8.641E-05 | -6.027E-04 | 2.181E-04 | 0 | 0 | 0 |
| 7 | 0 | -7.424E-03 | -8.022E-04 | -1.129E-04 | 7.24E-05 | 0 | 0 | 0 |
| 8 | 0 | 2.467E-03 | 1.974E-03 | -6.583E-05 | -1.064E-05 | 0 | 0 | 0 |
| 9 | -2.801 | -1.104E-02 | 1.66E-03 | 4.54E-05 | -1.187E-05 | -3.618E-08 | 1.493E-08 | 0 |
| 10 | 0 | 6.824E-04 | -6.541E-04 | 3.554E-05 | -3.363E-06 | 1.458E-07 | 0 | 0 |
| 11 | 0 | -5.235E-03 | -1.079E-04 | 2.561E-06 | -1.065E-07 | 2.285E-08 | -7.051E-10 | 0 |
| 12 | 0 | -1.364E-02 | 5.433E-04 | 6.508E-06 | -9.038E-07 | 1.326E-08 | 2.524E-10 | -5.812E-12 |
| 13 | -5.272 | -7.376E-03 | 4.108E-04 | -1.774E-05 | 4.801E-07 | -8.169E-09 | 8.638E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.758 | mm | 0.027 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 5.992 | mm | 0.12 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
