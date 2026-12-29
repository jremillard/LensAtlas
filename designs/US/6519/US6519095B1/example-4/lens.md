# Zoom lens, 9 elements, 39.153 to 153.049 mm, f/4.76 to 12.82

- lens: US6519095B1/example-4
- source: US6519095B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.153 to 153.049
- f_number: 4.76 to 12.82
- half_field_deg: 28.4 to 7.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 6
aspheric surfaces. The focal length is 39.153 to 153.049 mm at f/4.76 to 12.82, with a half field of
28.4 to 7.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 39.153 | 4.764 | 28.4 | 1.455 | 5.415 | 7.669 | 7.973139 |
| 2 | 75.004 | 7.474 | 15.75 | 6.39 | 4.401 | 3.749 | 25.420953 |
| 3 | 153.049 | 12.821 | 7.95 | 10.054 | 3.616 | 0.87 | 61.891013 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.776 | 3.1 | 1.497 / 81.54 | element 1 |
| 2 | -25.335 | 1 | 1.7725 / 49.6 | element 2 |
| 3 | -583.005 | d3 | air | asphere |
| 4 | -35.946 | 0.83 | 1.788 / 47.37 | element 3, asphere |
| 5 | 27.785 | 0.45 | air |  |
| 6 | -174.873 | 1.28 | 1.7552 / 27.51 | element 4, asphere |
| 7 | -20.42 | 0.8 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 22.995 | 0.712 | 1.80518 / 25.42 | element 5 |
| 10 | 12.202 | 3.74 | 1.48749 / 70.23 | element 6 |
| 11 | -11.56 | d11 | air | asphere |
| 12 | -9.727 | 0.8 | 1.788 / 47.37 | element 7, asphere |
| 13 | 125.767 | 0.55 | air |  |
| 14 | 1400.966 | 3.65 | 1.84666 / 23.78 | element 8 |
| 15 | -18.097 | 1.941 | air | asphere |
| 16 | -12.986 | 0.8 | 1.7432 / 49.34 | element 9 |
| 17 | -51.694 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.9528E-06 | -5.549E-08 | 4.433E-10 | -4.3855E-12 |
| 4 | 0 | -7.0283E-05 | -1.6612E-06 | 3.3048E-07 | -9.3189E-09 |
| 6 | 0 | -9.6189E-07 | 1.0425E-06 | -3.3554E-07 | 9.4266E-09 |
| 11 | 0 | 6.7767E-05 | -1.4835E-06 | 2.6595E-08 | -1.6932E-10 |
| 12 | 0 | 2.2419E-04 | -6.6874E-07 | 1.2478E-08 | 1.4553E-10 |
| 15 | 0 | 1.8839E-05 | -3.9415E-07 | 2.6966E-11 | 8.1863E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.153 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.973 | mm | 0.0319 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 75.004 | mm | 0.3 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.427 | mm | 0.102 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 153.049 | mm | 0.612 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.928 | mm | 0.248 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
