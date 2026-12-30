# Zoom lens, 12 elements, 6.55 to 61 mm, f/3.9 to 4

- lens: US8040615B2/example-8
- source: US8040615B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.55 to 61
- f_number: 3.9 to 4
- half_field_deg: 4.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus equipped
therewith". It has 12 elements and 4 aspheric surfaces. The focal length is 6.55 to 61 mm at f/3.9
to 4, with a half field of 4.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.55 | 3.9 | 4.358 | 0.7469 | 17.63827 | 1.99764 | 7.68233 | 2.87011 | 2.042013 |
| 2 | 30 | 4 | not given | 12.21974 | 6.16543 | 0.85035 | 2.90191 | 8.79782 | 2.042136 |
| 3 | 61 | 4 | not given | 15.17127 | 3.2139 | 0.5552 | 10.59213 | 1.40275 | 2.042369 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.955 | 1.4 | 1.92286 / 20.88 | element 1 |
| 2 | 20.81 | 5.9 | 1.4565 / 90.22 | element 2 |
| 3 | 222.0859 | 0.1 | air |  |
| 4 | 17.1799 | 5.3 | 1.45457 / 90.91 | element 3, asphere |
| 5 | 331.1581 | d5 | air |  |
| 6 | -55.2024 | 1 | 1.85135 / 40.1 | element 4 |
| 7 | 4.0941 | 2.5 | air | asphere |
| 8 | -52.5834 | 1 | 1.883 / 40.77 | element 5 |
| 9 | 36.3122 | 0.1 | air |  |
| 10 | 10.8248 | 1.5 | 1.94595 / 17.98 | element 6 |
| 11 | 42.0827 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 5.359 | 2.1 | 1.51428 / 63.97 | element 7, asphere |
| 14 | -18.4083 | 0.9 | air |  |
| 15 | -105.1597 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 6.1759 | 0.5 | air |  |
| 17 | 14.0411 | 1.8 | 1.456 / 91.2 | element 9 |
| 18 | -12.8987 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 7.6567 | 1 | 1.49782 / 82.56 | element 10, conic |
| 21 | 7.8294 | d21 | air |  |
| 22 | 9.4449 | 1 | 2.00069 / 25.46 | element 11 |
| 23 | 6.5133 | 2.6 | 1.45559 / 91.3 | element 12 |
| 24 | -46.4002 | d24 | air | asphere |
| 25 | infinity | 0.9 | 1.54437 / 70.51 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.5 | 3.6411E-06 | 0 |
| 7 | -1.8224 | 2.1465E-03 | -2.5577E-05 |
| 13 | -0.6927 | -1.3376E-04 | 0 |
| 20 | -0.5599 | 0 | 0 |
| 24 | -100 | -3.158E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.55 | mm | 0.0262 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.04158 | mm | 0.00817 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.04158 | mm | 0.015 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 61 | mm | 0.244 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.04158 | mm | 0.0305 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
