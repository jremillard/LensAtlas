# Miniature camera lens, 4 elements, 3.04 mm, f/2.2

- lens: US9671587B2/example-7
- source: US9671587B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of five optical
elements". It has 4 elements and 10 aspheric surfaces. The focal length is 3.04 mm at f/2.2, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.147 | air | stop |
| 2 | 1.376 | 0.642 | 1.544 / 55.57 | element 1, asphere |
| 3 | -6.877 | 0.015 | air | asphere |
| 4 | 20.78 | 0.19 | 1.635 / 23.91 | element 2, asphere |
| 5 | 2.356 | 0.545 | air | asphere |
| 6 | -2.016 | 0.766 | 1.544 / 55.57 | element 3, asphere |
| 7 | -0.61 | 0.064 | air | asphere |
| 8 | 2.923 | 0.27 | 1.535 / 56.16 | element 4, asphere |
| 9 | 0.561 | 0.238 | air | asphere |
| 10 | infinity | 0.2 | 1.535 / 56.16 | asphere |
| 11 | infinity | 0.21 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0454 | -5.104E-02 | 1.173E-01 | -3.819E-01 | 9.045E-03 | 7.462E-01 | -1.145E+00 | 4.398E-11 |
| 3 | 19.43 | -2.582E-01 | 9.504E-01 | -3.813E+00 | 6.848E+00 | -6.288E+00 | 2.367E+00 | 2.078E-05 |
| 4 | 0 | -1.939E-01 | 1.031E+00 | -4.297E+00 | 8.155E+00 | -7.332E+00 | 2.903E+00 | 0 |
| 5 | 5.091 | 4.344E-02 | 9.404E-02 | -7.332E-01 | 1.596E+00 | -1.432E+00 | 6.301E-01 | 0 |
| 6 | 0.571 | 2.973E-02 | -2.615E-01 | 3.604E-01 | -1.984E-01 | -1.182E-05 | 0 | 0 |
| 7 | -4.387 | -2.214E-01 | 1.126E-01 | -9.494E-02 | 5.552E-02 | 5.303E-02 | -3.201E-02 | 0 |
| 8 | 0 | -2.93E-01 | 7.071E-02 | 1.607E-02 | -9.169E-03 | 1.059E-03 | 0 | 0 |
| 9 | -5.466 | -1.806E-01 | 8.694E-02 | -4.18E-02 | 1.181E-02 | -1.612E-03 | 6.331E-05 | 0 |
| 10 | 0 | 2.284E-02 | -4.013E-03 | -3.028E-04 | 8.434E-06 | 0 | 0 | 0 |
| 11 | 0 | 2.862E-02 | -3.626E-03 | -5.976E-04 | 2.217E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.29 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.919047). The patent means something else, or the number was misread.
