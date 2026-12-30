# Zoom lens, 13 elements, 5.2 to 35 mm, f/3.41 to 5.91

- lens: US7719773B2/example-1
- source: US7719773B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.2 to 35
- f_number: 3.41 to 5.91
- half_field_deg: 38.9 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens unit and imaging apparatus". It has 13
elements and 7 aspheric surfaces. The focal length is 5.2 to 35 mm at f/3.41 to 5.91, with a half
field of 38.9 to 6.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d22 | d24 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.41 | 38.9 | 1.174 | 10.164 | 12.128 | 2.688 | 2.41 | 3.228 | 0.663235 |
| 2 | 35 | 5.91 | 6.8 | 10.769 | 0.569 | 0.5 | 14.316 | 5.15 | 0.488 | 0.667127 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.7152 | 0.7 | 1.92286 / 18.9 | element 1 |
| 2 | 10.6078 | 4.3 | air | asphere |
| 3 | infinity | 8 | 1.883 / 40.76 |  |
| 4 | infinity | 8 | 1.883 / 40.76 |  |
| 5 | infinity | 0.1 | air |  |
| 6 | 71.87173 | 2.64346 | 1.51633 / 64.14 | element 2 |
| 7 | -16.44232 | 0.1 | air |  |
| 8 | 16.69061 | 1.85042 | 1.64 / 60.08 | element 3 |
| 9 | 70.74017 | d9 | air |  |
| 10 | -18.06772 | 0.8 | 2.0033 / 28.27 | element 4 |
| 11 | 13.70265 | 1.3431 | air | asphere |
| 12 | -8.40441 | 0.8 | 1.58913 / 61.15 | element 5 |
| 13 | 35.84699 | 1.37144 | 1.92286 / 18.9 | element 6 |
| 14 | -14.82566 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 10.40018 | 2.55979 | 1.717 / 47.93 | element 7, asphere |
| 17 | 695.1936 | 4.38175 | air |  |
| 18 | 10.62658 | 3.0322 | 1.618 / 63.33 | element 8 |
| 19 | -8.68306 | 0.8 | 1.90366 / 31.32 | element 9 |
| 20 | 7.41539 | 0.47196 | air |  |
| 21 | 7.95016 | 2.41954 | 1.48749 / 70.24 | element 10 |
| 22 | -28.32715 | d22 | air | asphere |
| 23 | 21.13305 | 0.8 | 1.92286 / 18.9 | element 11 |
| 24 | 10.38558 | d24 | air | asphere |
| 25 | 20.33524 | 3 | 1.48749 / 70.24 | element 12, asphere |
| 26 | -11.38514 | d26 | air |  |
| 27 | -12.24222 | 0.8 | 1.7725 / 49.6 | element 13, asphere |
| 28 | -20.52607 | 0.37154 | air |  |
| 29 | infinity | 0.3 | 1.523 / 58 |  |
| 30 | infinity | 0.1 | air |  |
| 31 | infinity | 0.5 | 1.5 / 64 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.94417E-05 | -4.97773E-07 | 4.02699E-09 | -5.50352E-11 |
| 11 | 0 | -9.62647E-05 | 5.51477E-07 | -7.04684E-08 | 1.55863E-09 |
| 16 | 0 | -4.7412E-05 | 1.07836E-07 | -5.65417E-09 | 6.42398E-11 |
| 22 | 0 | 1.93283E-04 | 1.97214E-06 | -2.90612E-07 | 5.81603E-09 |
| 24 | 0 | 3.10126E-04 | 3.13472E-06 | 8.92131E-07 | -3.31098E-08 |
| 25 | 0 | 1.54388E-04 | 1.44637E-05 | 4.02382E-08 | -9.54432E-09 |
| 27 | 0 | 5.46346E-04 | -2.99878E-05 | 6.59274E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints the spaces of an intermediate position, without its focal length: d9 6.241,
  d14 5.098, d15 6.705, d22 8.111, d24 5.032, d26 0.606.
