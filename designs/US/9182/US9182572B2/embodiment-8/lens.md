# Miniature camera lens, 5 elements, 3.74 mm, f/2.32

- lens: US9182572B2/embodiment-8
- source: US9182572B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.32
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.74 mm at f/2.32, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.199 | air | stop |
| 2 | 1.57 | 0.784 | 1.542 / 62.9 | element 1, asphere |
| 3 | -117.157 | 0.254 | air | asphere |
| 4 | -1.444 | 0.2 | 1.639 / 23.5 | element 2, asphere |
| 5 | -2.973 | 0.122 | air | asphere |
| 6 | 2.684 | 0.353 | 1.544 / 55.9 | element 3, asphere |
| 7 | 8.081 | 0.457 | air | asphere |
| 8 | -1.423 | 0.382 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.227 | 0.03 | air | asphere |
| 10 | 1.353 | 0.75 | 1.565 / 40 | element 5, asphere |
| 11 | 1.258 | 0.726 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0952 | -2.5246E-03 | 1.8483E-01 | -7.2096E-01 | 1.2933E+00 | -1.2272E+00 | 4.4167E-01 | 0 |
| 3 | -1 | -5.2545E-02 | -5.1851E-01 | 2.2433E+00 | -6.169E+00 | 8.0819E+00 | -3.8126E+00 | 0 |
| 4 | -5.2055 | 3.1982E-02 | -4.9692E-01 | 1.7601E+00 | -4.1847E+00 | 6.5047E+00 | -4.2547E+00 | 6.9786E-01 |
| 5 | -42.225 | -2.7792E-02 | -2.4175E-01 | 1.4389E+00 | -3.1196E+00 | 3.784E+00 | -2.0656E+00 | 4.2724E-01 |
| 6 | -2.8329 | -1.3163E-01 | -1.2346E-01 | 2.2078E-01 | -2.936E-01 | 1.0145E-01 | 5.9871E-03 | -1.7676E-02 |
| 7 | -1 | 6.2298E-02 | -2.8878E-01 | 3.7814E-01 | -3.059E-01 | 1.4112E-01 | -3.4219E-02 | 1.4578E-03 |
| 8 | -25.844 | -1.5142E-01 | 5.9924E-01 | -1.672E+00 | 2.4838E+00 | -2.0156E+00 | 8.6405E-01 | -1.5678E-01 |
| 9 | -0.31327 | 4.1509E-02 | 3.2482E-02 | -2.2542E-01 | 3.2208E-01 | -1.9167E-01 | 5.2011E-02 | -5.3565E-03 |
| 10 | -12.838 | -1.3474E-01 | -1.1209E-02 | 5.451E-02 | -2.6373E-02 | 5.9794E-03 | -6.7708E-04 | 3.0829E-05 |
| 11 | -5.4605 | -9.8217E-02 | 4.2843E-02 | -1.5809E-02 | 4.0173E-03 | -6.6904E-04 | 6.3729E-05 | -2.491E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.63 | mm | 0.037 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.22 | mm | 0.0578 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.56 | mm | 0.0605 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.13 | mm | 0.137 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
