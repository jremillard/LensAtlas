# Wide-angle lens, 6 elements, 1.82 mm, f/2.3

- lens: US10782506B2/embodiment-8
- source: US10782506B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: 2.3
- half_field_deg: 58.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.82 mm at f/2.3, with a half field of 58.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.636 | 0.604 | 1.534 / 55.9 | element 1, asphere |
| 2 | 9.309 | 0.418 | air | asphere |
| 3 | infinity | 0.076 | air | stop |
| 4 | -7.676 | 0.239 | 1.669 / 19.5 | element 2, asphere |
| 5 | 100 | 0.04 | air | asphere |
| 6 | 8.209 | 0.655 | 1.544 / 56 | element 3, asphere |
| 7 | -1.016 | -0.2 | air | asphere |
| 8 | infinity | 0.24 | air |  |
| 9 | 18.371 | 0.85 | 1.544 / 56 | element 4, asphere |
| 10 | -1.53 | 0.279 | air | asphere |
| 11 | -0.583 | 0.28 | 1.669 / 19.5 | element 5, asphere |
| 12 | -1.054 | 0.284 | air | asphere |
| 13 | 1.01 | 0.328 | 1.633 / 23.4 | element 6, asphere |
| 14 | 0.866 | 0.4 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.329 | 2.1125E-01 | -1.4002E-01 | 9.2856E-02 | -3.8039E-02 | 9.2287E-03 | -8.7444E-04 | 0 |
| 2 | 82.507 | 4.002E-01 | -2.3043E-01 | -4.3009E-01 | 2.0085E+00 | -2.0747E+00 | 5.481E-01 | 0 |
| 4 | -90 | -3.817E-01 | 6.8889E-01 | -3.5835E+00 | 3.0627E-01 | 0 | 0 | 0 |
| 5 | -74.851 | -5.2385E-01 | 1.2635E+00 | -8.0097E-01 | -3.1877E+00 | 2.4738E+00 | 0 | 0 |
| 6 | 79.114 | -5.198E-01 | 1.3917E+00 | 3.2024E-02 | -4.6165E+00 | 7.142E+00 | -3.531E+00 | 0 |
| 7 | -0.22128 | -1.8295E-01 | 1.004E+00 | -3.5576E+00 | 1.0423E+01 | -2.0052E+01 | 2.1485E+01 | -8.8427E+00 |
| 9 | 41.209 | -1.4434E-01 | 6.4054E-01 | -1.1753E+00 | 1.3609E+00 | -1.1353E+00 | 5.7592E-01 | -1.2066E-01 |
| 10 | -1.6987 | 2.4992E-02 | -7.1556E-01 | 2.3104E+00 | -3.2956E+00 | 2.297E+00 | -7.5528E-01 | 9.3461E-02 |
| 11 | -1.6016 | 4.8998E-01 | -2.0893E+00 | 5.4002E+00 | -7.3656E+00 | 5.3942E+00 | -2.0061E+00 | 2.9712E-01 |
| 12 | -0.86845 | 2.2047E-01 | -2.9112E-01 | 4.5829E-01 | -2.809E-01 | 7.5812E-02 | -8.0668E-03 | 1.1505E-04 |
| 13 | -1.3485 | -7.3218E-01 | 3.2534E-01 | -4.5217E-01 | 5.3263E-01 | -2.7279E-01 | 6.3879E-02 | -5.7154E-03 |
| 14 | -0.96099 | -6.4244E-01 | 3.4864E-01 | -1.0962E-01 | 4.946E-03 | 7.3268E-03 | -1.9383E-03 | 1.5148E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.48 | mm | 0.0518 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.65 | mm | 0.0852 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.56 | mm | 0.0205 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -81.01 | mm | 0.648 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated -81.9685): very weak element (-81), about 1%
  difference is within the rounding of the printed radii and indices.
