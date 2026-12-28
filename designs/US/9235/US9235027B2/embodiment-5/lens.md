# Miniature camera lens, 6 elements, 3.79 mm, f/2

- lens: US9235027B2/embodiment-5
- source: US9235027B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.79 mm at f/2, with a half
field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.29 | air | stop |
| 2 | 1.661 | 0.53 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.488 | 0.091 | air | asphere |
| 4 | 2.395 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.446 | 0.448 | air | asphere |
| 6 | 7.57 | 0.469 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.783 | 0.416 | air | asphere |
| 8 | -0.783 | 0.327 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.111 | 0.03 | air | asphere |
| 10 | 1.582 | 0.513 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.715 | 0.52 | air | asphere |
| 12 | -2.783 | 0.32 | 1.535 / 55.7 | element 6, asphere |
| 13 | 18.229 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11848 | -1.5217E-03 | 3.2135E-02 | -4.6992E-02 | 5.1022E-02 | -2.4081E-02 | -2.0016E-03 | -7.0639E-04 |
| 3 | 40.101 | -1.2665E-01 | 3.0414E-01 | -3.7046E-01 | 2.3379E-01 | -8.4477E-02 | 5.9927E-04 | -1.1309E-05 |
| 4 | -25.829 | -9.1181E-02 | 2.0535E-01 | -1.8078E-01 | 3.2837E-02 | -5.5264E-03 | 2.4583E-03 | 1.3719E-09 |
| 5 | -4.4683 | -5.4365E-02 | 1.9652E-01 | -1.3093E-01 | 1.4682E-02 | 2.2145E-02 | -5.9433E-03 | -3.6045E-10 |
| 6 | 16.709 | -6.2951E-02 | 2.1528E-02 | -9.1208E-02 | 9.2006E-02 | -2.7971E-02 | 3.7774E-02 | -2.181E-02 |
| 7 | 4.4698 | -3.7903E-02 | 7.8415E-02 | -2.052E-01 | 3.2023E-01 | -3.1904E-01 | 1.9692E-01 | -4.811E-02 |
| 8 | -2.8741 | -4.3638E-03 | 3.6416E-02 | 1.3866E-02 | -6.0749E-03 | -5.436E-04 | -7.8736E-04 | -4.7704E-07 |
| 9 | -1.0053 | 9.7826E-02 | -1.442E-02 | 2.5114E-02 | -6.2422E-03 | -5.2653E-04 | 1.1945E-05 | 0 |
| 10 | -11.436 | 5.1284E-02 | -1.7255E-01 | 1.5201E-01 | -8.2056E-02 | 2.4838E-02 | -3.7282E-03 | 2.1448E-04 |
| 11 | -5.151 | 3.7167E-02 | -1.4244E-01 | 1.0769E-01 | -4.6802E-02 | 1.246E-02 | -1.8686E-03 | 1.1843E-04 |
| 12 | 0.17391 | 1.4839E-03 | -7.9218E-02 | 7.6806E-02 | -2.823E-02 | 5.2176E-03 | -4.7994E-04 | 1.727E-05 |
| 13 | 0.70381 | -7.1133E-02 | -1.3458E-02 | 3.1633E-02 | -1.4855E-02 | 3.2609E-03 | -3.4244E-04 | 1.3777E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.36 | mm | 0.0509 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.67 | mm | 0.0374 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
