# Miniature camera lens, 7 elements, 3.44 mm, f/2.2

- lens: US10067313B2/example-1
- source: US10067313B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 3.44 mm at f/2.2, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.255 | 0.317 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.436 | 0.065 | air | stop, asphere |
| 3 | 2.4 | 0.5 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -8.336 | 0.071 | air | asphere |
| 5 | 5.37 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 2.997 | 0.436 | air | asphere |
| 7 | -1.358 | 0.315 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.506 | 0.048 | air | asphere |
| 9 | 57.269 | 0.557 | 1.5346 / 56.1 | element 5, asphere |
| 10 | -1.579 | 0.072 | air | asphere |
| 11 | 6.586 | 0.39 | 1.6355 / 24 | element 6, asphere |
| 12 | 5.835 | 0.197 | air | asphere |
| 13 | -3.293 | 0.359 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 2.281 | 0.3 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.114E-01 | 1.716E-01 | -6.753E-01 | 9.113E-01 | -4.349E-01 | -1.715E-01 | 2.03E-01 |
| 2 | 0 | -2.098E-01 | 4.528E-01 | -3.217E+00 | 6.995E+00 | -4.687E+00 | -2.463E+00 | 3.568E+00 |
| 3 | 0 | -4.97E-02 | -1.5E-01 | -7.221E-01 | 1.724E+00 | -6.829E-01 | -6.475E-01 | 6.175E-01 |
| 4 | 0 | -2.271E-01 | -7.422E-02 | 3.681E-02 | 4.386E-01 | -6.822E-01 | 3.633E-01 | 1.075E-01 |
| 5 | 0 | -2.983E-01 | -5.158E-01 | 1.744E+00 | -2.258E+00 | 1.053E+00 | 8.637E-01 | -7.917E-01 |
| 6 | 0 | -7.205E-02 | -4.15E-01 | 1.298E+00 | -1.771E+00 | 8.587E-01 | 2.137E-01 | -2.201E-01 |
| 7 | 0 | 2.681E-01 | -2.03E-01 | 2.977E-01 | 5.153E-02 | -5.83E-01 | 3.652E-01 | -1.807E-02 |
| 8 | 0 | 1.636E-01 | -1.044E-01 | 1.139E-01 | -4.936E-02 | 4.089E-03 | -5.458E-03 | 7.198E-03 |
| 9 | 0 | -2.036E-02 | 1.008E-01 | -9.426E-02 | 3.535E-02 | 4.329E-03 | -6.757E-03 | 8.93E-04 |
| 10 | 0 | 9.355E-02 | 6.215E-02 | 7.676E-03 | -9.918E-03 | -4.698E-04 | -2.538E-04 | 2.68E-04 |
| 11 | 0 | -9.058E-02 | 1.506E-02 | -7.881E-03 | 7.829E-03 | -5.24E-04 | -3.709E-04 | -1.445E-04 |
| 12 | 0 | -1.402E-01 | 4.012E-02 | 1.525E-03 | -2.457E-03 | -1.461E-05 | 1.635E-04 | -3.523E-05 |
| 13 | 0 | -6.802E-02 | 1.037E-01 | -4.345E-02 | 1.099E-02 | -3.796E-03 | 1.273E-03 | -1.683E-04 |
| 14 | 0 | -1.616E-01 | 1.157E-01 | -6.605E-02 | 2.465E-02 | -5.885E-03 | 8.025E-04 | -4.741E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
