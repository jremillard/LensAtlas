# Zoom lens, 9 elements, 1 to 5.65 mm, f/3.51 to 5.36

- lens: US7920332B2/example-2
- source: US7920332B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.65
- f_number: 3.51 to 5.36
- half_field_deg: 38.22 to 7.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable-focal-length lens system and imaging
apparatus". It has 9 elements and 5 aspheric surfaces. The focal length is 1 to 5.65 mm at f/3.51 to
5.36, with a half field of 38.22 to 7.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.51 | 38.22 | 0.078 | 1.58 | 0.606 | 0.929 | 0.302 | 0.274476 |
| 2 | 2.43 | 4.61 | 16.905 | 1.047 | 0.68 | 0.843 | 1.7 | 0.194 | 0.274105 |
| 3 | 5.65 | 5.36 | 7.29 | 2.016 | 0.036 | 1.27 | 1.918 | 0.194 | 0.271062 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0714 | 0.117 | 1.92286 / 20.8 | element 1 |
| 2 | 1.8622 | 0.688 | 1.835 / 42.98 | element 2 |
| 3 | 11.8814 | d3 | air |  |
| 4 | 3.8787 | 0.126 | 1.883 / 40.8 | element 3 |
| 5 | 0.8935 | 0.37 | air | asphere |
| 6 | -5.1604 | 0.087 | 1.755 / 52.3 | element 4 |
| 7 | 1.7476 | 0.106 | air |  |
| 8 | 1.6441 | 0.186 | 1.94595 / 17.98 | element 5 |
| 9 | 3.3666 | d9 | air |  |
| 10 | infinity | 0.408 | air | stop |
| 11 | 1.5001 | 0.485 | 1.59201 / 67.05 | element 6, asphere |
| 12 | -1.7442 | d12 | air | asphere |
| 13 | -6.4928 | 0.326 | 1.883 / 40.8 | element 7 |
| 14 | -0.716 | 0.107 | 1.7552 / 27.53 | element 8 |
| 15 | 2.5339 | d15 | air | asphere |
| 16 | 5.8347 | 0.347 | 1.618 / 63.39 | element 9, asphere |
| 17 | -2.6796 | d17 | air |  |
| 18 | infinity | 0.181 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0.3279 | -3.27493E-02 | -1.48551E-01 |
| 11 | -0.9846 | -9.75031E-02 | -6.31318E-02 |
| 12 | 0 | -2.50704E-02 | 0 |
| 15 | 0 | 2.26151E-01 | 1.37797E-01 |
| 16 | 0 | 2.19957E-04 | 3.80373E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.274 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.43 | mm | 0.00972 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.274 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 5.65 | mm | 0.0226 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.274 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
