# Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.66

- lens: US7630139B2/example-3
- source: US7630139B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.743 to 32.255
- f_number: 3.5 to 5.66
- half_field_deg: 38.5 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 13 elements and 4 aspheric surfaces. The focal length is 4.743 to 32.255
mm at f/3.5 to 5.66, with a half field of 38.5 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.743 | 3.5 | 38.5 | 15.604 | 0.5699 | 3.3071 | 7.9513 | 1.2577 | 0.501744 |
| 2 | 13.414 | 4.445 | 14.541 | 6.9224 | 9.9838 | 2.5748 | 4.4818 | 4.7272 | 0.503304 |
| 3 | 32.255 | 5.661 | 6.2 | 0.6458 | 17.8352 | 1 | 0.9852 | 8.2238 | 0.508285 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.443 | 0.7 | 1.85135 / 40.1 | element 1 |
| 2 | 11.737 | 4 | air | asphere |
| 3 | infinity | 15.5 | 1.90366 / 31.3 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 22.882 | 1.69 | 1.94595 / 18 | element 2 |
| 6 | 165.032 | 0.6 | 1.7552 / 27.5 | element 3 |
| 7 | 16.99 | d7 | air |  |
| 8 | 22.942 | 2.57 | 1.62299 / 58.1 | element 4 |
| 9 | -12.475 | 0.6 | 1.84666 / 23.8 | element 5 |
| 10 | -44.4 | 0.1 | air |  |
| 11 | 22.982 | 1.62 | 1.72916 / 54.7 | element 6 |
| 12 | -54.967 | d12 | air |  |
| 13 | -12.239 | 0.6 | 1.7433 / 49.2 | element 7 |
| 14 | 4.115 | 2.77 | 1.84666 / 23.8 | element 8 |
| 15 | 7.704 | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 5.227 | 5 | 1.497 / 81.6 | element 9 |
| 18 | -5.774 | 0.4 | 1.8061 / 33.3 | element 10 |
| 19 | -22.621 | 0.1 | air |  |
| 20 | 12.341 | 1.11 | 1.58913 / 61.2 | element 11 |
| 21 | -18.637 | d21 | air | asphere |
| 22 | -12.577 | 0.4 | 1.6968 / 55.5 | element 12 |
| 23 | 15.069 | d23 | air |  |
| 24 | -78.636 | 1.45 | 1.607 / 27.1 | element 13, asphere |
| 25 | -11.204 | 0.5 | air | asphere |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.3717E-05 | -5.6183E-07 | 4.0949E-09 | -3.9349E-11 |
| 21 | 0 | 1.3083E-03 | 4.7871E-05 | -2.666E-06 | 3.7075E-07 |
| 24 | 0 | -7.3547E-03 | 1.381E-03 | -8.353E-05 | 1.6501E-06 |
| 25 | 0 | -1.3377E-02 | 2.4865E-03 | -1.5059E-04 | 3.0003E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.743 | mm | 0.019 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.414 | mm | 0.0537 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 32.255 | mm | 0.129 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
