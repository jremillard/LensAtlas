# Zoom lens, 8 elements, 38.9 to 102.501 mm, f/4.32 to 7.45

- lens: US6327100B1/example-20
- source: US6327100B1
- example: Example 20, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 102.501
- f_number: 4.32 to 7.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 38.9 to 102.501 mm at f/4.32 to 7.45. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.316 | not given | 2 | 1.58525 | 7.15929 | 7.080424 |
| 2 | 63.1 | 5.205 | not given | 11.21359 | 0.37 | 3.94703 | 19.137886 |
| 3 | 102.501 | 7.45 | not given | 16.74605 | 2.01225 | 1.5 | 39.816985 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.492 | 2.75 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 474.3321 | 1 | 1.79952 / 42.22 | element 2 |
| 3 | 31.5033 | d3 | air |  |
| 4 | -21.1491 | 0.9138 | 1.717 / 47.92 | element 3 |
| 5 | -51.3952 | 0.8666 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 12.729 | 5.5579 | 1.80518 / 25.42 | element 4 |
| 8 | 6.9185 | 4.9171 | 1.57099 / 50.8 | element 5 |
| 9 | -19.8296 | d9 | air | asphere |
| 10 | -11.0129 | 1 | 1.788 / 47.37 | element 6, asphere |
| 11 | -109.9254 | 0.05 | air |  |
| 12 | -111.1094 | 3.2 | 1.84666 / 23.78 | element 7 |
| 13 | -18.1871 | 3.5 | air |  |
| 14 | -10.8935 | 1 | 1.788 / 47.37 | element 8, asphere |
| 15 | -26 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.0435E-06 | -4.9824E-08 | 7.0504E-10 | -7.3534E-12 |
| 9 | 0 | 1.402E-04 | -1.8453E-06 | 1.2534E-07 | -2.6473E-09 |
| 10 | 0 | 1.8245E-04 | 1.4492E-06 | -6.7267E-09 | 1.1881E-10 |
| 14 | 0 | -1.1125E-05 | 2.6278E-07 | -5.7782E-09 | 7.0254E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 20 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.081 | mm | 0.0283 | printed | lens table of Example 20 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Example 20 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.138 | mm | 0.0766 | printed | lens table of Example 20 in text.md |
| f_3 | focal length | position 3 | 102.501 | mm | 0.41 | printed | lens table of Example 20 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.817 | mm | 0.159 | printed | lens table of Example 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
