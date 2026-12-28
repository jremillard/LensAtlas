# Miniature camera lens, 6 elements, 3.29 mm, f/2.22

- lens: US10330891B2/embodiment-8
- source: US10330891B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- f_number: 2.22
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.29 mm at f/2.22, with a half field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.043 | air | stop |
| 2 | 2.96 | 0.4 | 1.544 / 55.9 | element 1, asphere |
| 3 | -11.862 | 0.03 | air | asphere |
| 4 | -32.493 | 0.516 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.208 | 0.05 | air | asphere |
| 6 | 3.967 | 0.24 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.778 | 0.397 | air | asphere |
| 8 | 5.046 | 0.264 | 1.639 / 23.5 | element 4, asphere |
| 9 | 5.242 | 0.332 | air | asphere |
| 10 | -76.201 | 0.652 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.328 | 0.351 | air | asphere |
| 12 | 2.529 | 0.32 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.702 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.191 | -5.5418E-02 | -3.9164E-02 | -3.2376E-01 | 9.3809E-01 | -1.1734E+00 | 6.1527E-01 | 0 |
| 3 | -5.1448 | -2.1487E-01 | 3.7182E-01 | -2.3442E-01 | 8.7399E-02 | -1.6323E-01 | 1.2622E-01 | 0 |
| 4 | -40.466 | -7.5396E-02 | 3.8424E-01 | -2.5733E-02 | -4.3303E-01 | 3.2092E-01 | -6.4058E-02 | 0 |
| 5 | -64.952 | -2.2352E-01 | 5.33E-01 | -1.1428E+00 | 1.6575E+00 | -1.3004E+00 | 3.9534E-01 | 0 |
| 6 | -19.137 | -1.572E-01 | 1.975E-01 | -4.8363E-01 | 8.9133E-01 | -7.8094E-01 | 2.4965E-01 | 0 |
| 7 | 0.24372 | -2.1598E-01 | 2.4977E-01 | -3.8034E-01 | 4.7185E-01 | -3.1876E-01 | 8.5993E-02 | 0 |
| 8 | 0.19977 | -5.6465E-02 | -2.5889E-01 | 6.2364E-01 | -6.7568E-01 | 3.556E-01 | -7.3054E-02 | 0 |
| 9 | 5.5806 | 1.9136E-02 | -4.5395E-01 | 6.8827E-01 | -5.3274E-01 | 2.0703E-01 | -3.0898E-02 | 3.5438E-04 |
| 10 | -1.0001 | 2.7675E-01 | -3.5814E-01 | 2.2588E-01 | -7.8624E-02 | 1.0388E-02 | 1.0372E-03 | -2.8753E-04 |
| 11 | -1.5413 | 3.5799E-01 | -2.689E-01 | 8.2765E-02 | -1.3616E-03 | -5.0157E-03 | 1.0902E-03 | -7.3801E-05 |
| 12 | -90 | -1.8875E-01 | 9.9525E-02 | -1.3837E-01 | 9.5851E-02 | -2.9948E-02 | 4.4107E-03 | -2.522E-04 |
| 13 | -5.1191 | -1.0147E-01 | 4.3791E-02 | -1.6897E-02 | 4.2777E-03 | -6.1586E-04 | 4.278E-05 | -1.0073E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0132 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.5 | mm | 0.052 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.1 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 138.77 | mm | 1.11 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
