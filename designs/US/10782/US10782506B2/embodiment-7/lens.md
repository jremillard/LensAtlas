# Wide-angle lens, 6 elements, 1.83 mm, f/2.4

- lens: US10782506B2/embodiment-7
- source: US10782506B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.4
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.83 mm at f/2.4, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100 | 0.518 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.912 | 0.403 | air | asphere |
| 3 | infinity | 0.067 | air | stop |
| 4 | -43.201 | 0.227 | 1.66 / 20.4 | element 2, asphere |
| 5 | 7.257 | 0.051 | air | asphere |
| 6 | 13.62 | 0.66 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.945 | -0.2 | air | asphere |
| 8 | infinity | 0.24 | air |  |
| 9 | 11.165 | 0.919 | 1.544 / 55.9 | element 4, asphere |
| 10 | -1.438 | 0.281 | air | asphere |
| 11 | -0.577 | 0.28 | 1.66 / 20.4 | element 5, asphere |
| 12 | -1.038 | 0.352 | air | asphere |
| 13 | 1.124 | 0.3 | 1.639 / 23.5 | element 6, asphere |
| 14 | 0.924 | 0.4 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.804 | 1.5727E-01 | -5.8766E-02 | 1.4725E-02 | 7.4826E-03 | -3.7295E-03 | 4.1923E-04 | 0 |
| 2 | -2.6042 | 2.9443E-01 | 6.5113E-01 | -3.9461E+00 | 1.133E+01 | -1.491E+01 | 7.0401E+00 | 0 |
| 4 | -90 | -4.3376E-01 | 1.2395E-01 | -1.013E+00 | -6.6061E+00 | 0 | 0 | 0 |
| 5 | -74.851 | -4.9087E-01 | 8.8813E-01 | -1.3067E-01 | -3.403E+00 | 1.737E+00 | 0 | 0 |
| 6 | -86.745 | -3.6805E-01 | 3.7001E-01 | 4.9943E+00 | -1.62E+01 | 2.0008E+01 | -9.0106E+00 | 0 |
| 7 | -0.28287 | -6.769E-02 | -2.9225E-01 | 2.5052E+00 | -5.9415E+00 | 6.9575E+00 | -2.5205E+00 | -2.5737E-01 |
| 9 | 41.209 | -1.2626E-01 | 3.279E-01 | -1.9351E-01 | -1.9137E-01 | 3.6604E-01 | -2.2802E-01 | 5.2665E-02 |
| 10 | -1.8045 | 1.2495E-02 | -3.7485E-01 | 1.031E+00 | -1.414E+00 | 1.01E+00 | -3.4985E-01 | 4.6921E-02 |
| 11 | -1.6207 | 3.5404E-01 | -8.8339E-01 | 1.8658E+00 | -2.348E+00 | 1.6197E+00 | -5.6302E-01 | 7.6913E-02 |
| 12 | -0.85522 | 1.8032E-01 | 4.5143E-02 | -1.7118E-01 | 2.3402E-01 | -1.4009E-01 | 3.8004E-02 | -3.8891E-03 |
| 13 | -1.3882 | -7.3419E-01 | 3.5824E-01 | -4.688E-01 | 4.9699E-01 | -2.3618E-01 | 5.1713E-02 | -4.3327E-03 |
| 14 | -0.93618 | -6.1683E-01 | 3.5245E-01 | -1.4464E-01 | 3.6243E-02 | -4.8798E-03 | 3.0608E-04 | -7.2507E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.4 | mm | 0.0752 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.49 | mm | 0.156 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
