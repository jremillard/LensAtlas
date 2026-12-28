# Zoom lens, 13 elements, 1 to 3.45 mm, f/4.66 to 6.48

- lens: US8837056B2/example-3
- source: US8837056B2
- example: Working Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.45
- f_number: 4.66 to 6.48
- half_field_deg: 13.97 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 13 elements
and 3 aspheric surfaces. The focal length is 1 to 3.45 mm at f/4.66 to 6.48, with a half field of
13.97 to 4.1 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 4.66 | 13.97 | 0.285 | 0.286 | 0.263 | 0.115 | 0.336219 |
| 2 | 2 | 5.27 | 6.97 | 0.581 | 0.125 | 0.257 | 0.121 | 0.545485 |
| 3 | 3.45 | 6.48 | 4.1 | 0.723 | 0.028 | 0.298 | 0.08 | 0.913494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.499 | 0.027 | 1.8061 / 33.27 | element 1 |
| 2 | 0.878 | 0.116 | 1.497 / 81.61 | element 2 |
| 3 | -2.145 | 0.004 | air |  |
| 4 | 1.101 | 0.051 | 1.497 / 81.61 | element 3 |
| 5 | 1.74 | d5 | air |  |
| 6 | -2.908 | 0.021 | 1.7859 / 43.93 | element 4 |
| 7 | 0.241 | 0.055 | 1.8467 / 23.78 | element 5 |
| 8 | 0.767 | 0.036 | air |  |
| 9 | -0.523 | 0.018 | 1.8348 / 42.72 | element 6 |
| 10 | -8.838 | d10 | air |  |
| 11 | infinity | 0.018 | air | stop |
| 12 | 0.882 | 0.046 | 1.9037 / 31.31 | element 7 |
| 13 | -0.838 | 0.005 | air |  |
| 14 | 0.456 | 0.064 | 1.497 / 81.61 | element 8 |
| 15 | -0.523 | 0.013 | 1.8467 / 23.78 | element 9 |
| 16 | 0.942 | d16 | air |  |
| 17 | 0.743 | 0.053 | 1.4875 / 70.44 | element 10, asphere |
| 18 | -0.662 | d18 | air |  |
| 19 | -8.903 | 0.016 | 1.5533 / 71.68 | element 11, asphere |
| 20 | 0.301 | 0.231 | air | asphere |
| 21 | 0.529 | 0.101 | 1.5927 / 35.45 | element 12 |
| 22 | -0.536 | 0.016 | 1.883 / 40.8 | element 13 |
| 23 | 3.417 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.91591E+00 | -6.36994E+01 | 6.22255E+03 | -1.58779E+05 |
| 19 | 0 | -4.72994E+00 | 0 | 0 | 0 |
| 20 | 0 | -7.75169E+00 | -2.04868E+02 | 1.31859E+04 | -3.39909E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.333 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.545 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 3.45 | mm | 0.0138 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.911 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
