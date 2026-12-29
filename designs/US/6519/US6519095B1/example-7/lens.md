# Zoom lens, 8 elements, 39.298 to 150.5 mm, f/4.99 to 13.05

- lens: US6519095B1/example-7
- source: US6519095B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.298 to 150.5
- f_number: 4.99 to 13.05
- half_field_deg: 27.95 to 8.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 3
aspheric surfaces. The focal length is 39.298 to 150.5 mm at f/4.99 to 13.05, with a half field of
27.95 to 8.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.298 | 4.991 | 27.95 | 1.426 | 11.402 | 7.270149 |
| 2 | 67.57 | 7.316 | 17.55 | 6.731 | 6.569 | 21.740285 |
| 3 | 150.5 | 13.048 | 8.15 | 12.612 | 1.59 | 61.256067 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.602 | 3.75 | 1.497 / 81.54 | element 1 |
| 2 | -39.868 | 0.1 | air |  |
| 3 | -42.611 | 1.16 | 1.788 / 47.37 | element 2 |
| 4 | 75.616 | d4 | air |  |
| 5 | -56.461 | 1 | 1.8061 / 40.92 | element 3 |
| 6 | 24.45 | 1.5 | 1.68893 / 31.07 | element 4 |
| 7 | -1702.697 | 1 | air | asphere |
| 8 | infinity | 3 | air | stop |
| 9 | -1372.401 | 2.07 | 1.48749 / 70.23 | element 5 |
| 10 | -10.712 | d10 | air |  |
| 11 | -15.222 | 1.008 | 1.803 / 46.66 | element 6 |
| 12 | -96.645 | 0.406 | air |  |
| 13 | -86.666 | 3.038 | 1.76182 / 26.52 | element 7, asphere |
| 14 | -17.654 | 1.477 | air |  |
| 15 | -11.325 | 1.12 | 1.7331 / 49.4 | element 8, asphere |
| 16 | -69.466 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.5428E-04 | 1.269E-06 | -6.7993E-08 | 6.1622E-09 |
| 13 | 0 | -4.1809E-06 | -6.6968E-07 | 1.4101E-08 | -1.3561E-10 |
| 15 | 0 | 7.9018E-05 | 1.5811E-06 | -2.1235E-08 | 1.8645E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.298 | mm | 0.157 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.266 | mm | 0.0291 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 67.57 | mm | 0.27 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.732 | mm | 0.0869 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 150.5 | mm | 0.602 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.23 | mm | 0.245 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
