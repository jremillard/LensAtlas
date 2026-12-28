# Miniature camera lens, 5 elements, 5.14 mm, f/2.69

- lens: US10578838B2/embodiment-11
- source: US10578838B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 2.69
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.14 mm at f/2.69, with a half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.413 | air | stop |
| 2 | 1.348 | 0.695 | 1.545 / 56 | element 1, asphere |
| 3 | 17.281 | 0.171 | air | asphere |
| 4 | -4.503 | 0.228 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.457 | 0.165 | air | asphere |
| 6 | 5.1 | 0.483 | 1.66 / 20.4 | element 3, asphere |
| 7 | -6.259 | 0.175 | air | asphere |
| 8 | -1.887 | 0.251 | 1.614 / 26 | element 4, asphere |
| 9 | -2.544 | 1.294 | air | asphere |
| 10 | -10.41 | 0.449 | 1.544 / 56 | element 5, asphere |
| 11 | 3.948 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14505 | 1.0531E-02 | 3.4699E-03 | 4.3779E-02 | -6.2851E-02 | 4.9011E-02 | 0 | 0 |
| 3 | 90 | -7.4476E-02 | 2.5938E-01 | -4.6718E-01 | 5.8377E-01 | -3.2582E-01 | 0 | 0 |
| 4 | 21.517 | -1.9175E-01 | 1.411E+00 | -3.6509E+00 | 5.9173E+00 | -5.411E+00 | 2.0293E+00 | 0 |
| 5 | 14.143 | -3.6149E-01 | 1.5923E+00 | -3.5843E+00 | 5.0637E+00 | -3.662E+00 | 7.6755E-01 | 0 |
| 6 | -99 | -2.3407E-01 | 1.722E-01 | 2.7106E-01 | -1.9611E+00 | 3.9617E+00 | -2.6767E+00 | 0 |
| 7 | 20.334 | -2.787E-01 | 1.8957E-01 | -6.3963E-01 | 1.1021E+00 | -6.3494E-01 | -4.1942E-02 | 0 |
| 8 | -2.7387 | -1.1548E-01 | 2.085E-01 | -2.0182E-03 | -1.6619E+00 | 4.2293E+00 | -4.3391E+00 | 1.5403E+00 |
| 9 | -19.514 | -3.7689E-02 | 4.2309E-01 | -5.7336E-01 | 4.0938E-01 | -2.0227E-01 | 6.8041E-02 | -1.0842E-02 |
| 10 | 15.624 | -1.5733E-01 | 1.2311E-01 | -6.4763E-02 | 2.2045E-02 | -4.3643E-03 | 4.5806E-04 | -1.9696E-05 |
| 11 | -40.413 | -1.0658E-01 | 5.9639E-02 | -2.6152E-02 | 7.2317E-03 | -1.2443E-03 | 1.1948E-04 | -4.6518E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.92 | mm | 0.111 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.2 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
