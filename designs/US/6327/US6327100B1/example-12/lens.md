# Zoom lens, 9 elements, 38.899 to 170.5 mm, f/4.23 to 12.36

- lens: US6327100B1/example-12
- source: US6327100B1
- example: Example 12, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.899 to 170.5
- f_number: 4.23 to 12.36
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 6
aspheric surfaces. The focal length is 38.899 to 170.5 mm at f/4.23 to 12.36. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 38.899 | 4.233 | not given | 2 | 4.18635 | 7.57624 | 7.152167 |
| 2 | 63 | 6.064 | not given | 7.03771 | 3.44383 | 5.06826 | 18.140573 |
| 3 | 170.5 | 12.355 | not given | 16.83611 | 4.09255 | 0.76416 | 56.976733 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.2499 | 3 | 1.497 / 81.54 | element 1, asphere |
| 2 | -34.35 | 0.1 | air |  |
| 3 | -34.0373 | 1 | 1.788 / 47.37 | element 2 |
| 4 | 141.606 | d4 | air |  |
| 5 | -23.6404 | 0.7704 | 1.788 / 47.37 | element 3, asphere |
| 6 | 108.9119 | 1.0871 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 51.972 | 1.0351 | 1.72825 / 28.46 | element 4, asphere |
| 9 | -24.8664 | d9 | air |  |
| 10 | 30.7493 | 0.703 | 1.80518 / 25.42 | element 5 |
| 11 | 11.2456 | 4 | 1.48749 / 70.23 | element 6 |
| 12 | -12.46 | d12 | air | asphere |
| 13 | -9.3838 | 0.7 | 1.788 / 47.37 | element 7, asphere |
| 14 | 82.3876 | 0.1 | air |  |
| 15 | 93.994 | 3.8 | 1.84666 / 23.78 | element 8 |
| 16 | -18.591 | 3.1 | air | asphere |
| 17 | -10.7107 | 0.48 | 1.788 / 47.37 | element 9 |
| 18 | -29.594 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.7309E-06 | 1.2867E-08 | 1.0173E-09 | -5.9905E-12 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 8 | 0 | -4.2948E-05 | -5.8967E-07 | 4.3206E-08 | -1.3004E-09 |
| 12 | 0 | 3.5172E-05 | -5.0215E-07 | -1.9435E-08 | 2.9223E-10 |
| 13 | 0 | 2.9996E-04 | 5.8601E-07 | -2.2238E-08 | 6.0535E-10 |
| 16 | 0 | 3.1651E-05 | -1.3318E-07 | -7.2577E-09 | 3.9663E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.899 | mm | 0.156 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.153 | mm | 0.0286 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.142 | mm | 0.0726 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 170.5 | mm | 0.682 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.984 | mm | 0.228 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
