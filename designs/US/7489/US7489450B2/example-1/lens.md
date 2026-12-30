# Zoom lens, 14 elements, 7.98 to 45.18 mm, f/3.4 to 5.78

- lens: US7489450B2/example-1
- source: US7489450B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.98 to 45.18
- f_number: 3.4 to 5.78
- half_field_deg: 70.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Lens unit and an image-sensing
apparatus therewith". It has 14 elements and 5 aspheric surfaces. The focal length is 7.98 to 45.18
mm at f/3.4 to 5.78, with a half field of 70.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d27 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 7.98 | 3.4 | 70.447 | 0.601 | 11.355 | 1.02 | 0.501204 |
| 2 | 19.17 | 4.52 | not given | 6.314 | 5.642 | 9.213 | 0.50315 |
| 3 | 45.18 | 5.78 | not given | 11.006 | 0.95 | 18.485 | 0.499761 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.29 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 23.049 | 2.3 | air |  |
| 3 | infinity | 11.4 | 1.883 / 40.79 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 39.492 | 1.825 | 1.62299 / 58.12 | element 2 |
| 6 | -51.788 | 0.1 | air |  |
| 7 | 15.124 | 1.855 | 1.497 / 81.61 | element 3 |
| 8 | 79.041 | d8 | air |  |
| 9 | 62.108 | 0.8 | 1.7725 / 49.77 | element 4 |
| 10 | 6.391 | 2.024 | air | asphere |
| 11 | -7.501 | 0.7 | 1.58913 / 61.25 | element 5 |
| 12 | 10.339 | 0.01 | 1.514 / 42.83 | element 6 |
| 13 | 10.339 | 1.511 | 1.8466 / 23.78 | element 7 |
| 14 | -47.554 | d14 | air |  |
| 15 | infinity | 1 | air |  |
| 16 | 16.369 | 4.81 | 1.6935 / 53.39 | element 8, asphere |
| 17 | -7.996 | 0.01 | 1.514 / 42.83 | element 9 |
| 18 | -7.996 | 0.7 | 1.84666 / 23.78 | element 10 |
| 19 | -16.577 | 0.1 | air |  |
| 20 | infinity | 10 | air |  |
| 21 | infinity | 1.689 | air |  |
| 22 | 27.523 | 2.018 | 1.497 / 81.61 | element 11 |
| 23 | -42.954 | 3.5 | air |  |
| 24 | -13.982 | 0.7 | 1.84666 / 23.78 | element 12 |
| 25 | 35.715 | 0.641 | air |  |
| 26 | 11.744 | 2.5 | 1.81359 / 25.73 | element 13 |
| 27 | 31.014 | d27 | air | asphere |
| 28 | 38.595 | 2.447 | 1.53048 / 55.72 | element 14, asphere |
| 29 | -17.832 | 0.432 | air | asphere |
| 30 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 31 | infinity | 2 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -7.1259357E-07 | -9.6542695E-06 | 1.4551445E-06 | -4.5506399E-08 |
| 16 | 0 | -7.6551995E-05 | -1.5120307E-06 | 1.955891E-07 | -6.4952426E-09 |
| 27 | 0 | 9.4322697E-05 | 7.9638893E-06 | -4.616119E-07 | 9.883202E-09 |
| 28 | 0 | -3.5458126E-04 | 4.703587E-05 | -2.8202467E-06 | 3.9484035E-08 |
| 29 | 0 | 2.1104642E-04 | 4.9241586E-05 | -3.5707683E-06 | 5.3790285E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.98 | mm | 0.0319 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 19.17 | mm | 0.0767 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 45.18 | mm | 0.181 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
