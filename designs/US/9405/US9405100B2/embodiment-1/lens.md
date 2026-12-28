# Miniature camera lens, 6 elements, 4.14 mm, f/2.2

- lens: US9405100B2/embodiment-1
- source: US9405100B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 2.2
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.14 mm at f/2.2, with a
half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.283 | air | stop |
| 2 | 1.688 | 0.523 | 1.544 / 55.9 | element 1, asphere |
| 3 | 47.745 | 0.036 | air | asphere |
| 4 | 3.044 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.685 | 0.38 | air | asphere |
| 6 | 7.907 | 0.274 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.945 | 0.186 | air | asphere |
| 8 | -205.4 | 0.36 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.494 | 0.347 | air | asphere |
| 10 | -0.818 | 0.3 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.15 | 0.072 | air | asphere |
| 12 | 2.293 | 1.229 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.946 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18655 | -6.1899E-04 | 2.8358E-02 | -5.0099E-02 | -3.4127E-03 | 9.9599E-02 | -7.7512E-02 | 0 |
| 3 | 5 | -4.5527E-02 | 1.262E-01 | -1.0849E-01 | -1.1151E-02 | 4.2875E-02 | -3.6527E-02 | 0 |
| 4 | -20.784 | -7.1197E-02 | 1.267E-01 | -3.6051E-02 | -1.2216E-01 | 4.4865E-02 | 1.5158E-02 | 0 |
| 5 | -5.0621 | 2.5381E-03 | 4.21E-02 | 9.4901E-02 | -2.287E-01 | 1.5329E-01 | -2.4257E-02 | 0 |
| 6 | 0 | -7.0538E-02 | -4.2775E-02 | 6.0982E-02 | -4.2446E-02 | -4.0004E-11 | 0 | 0 |
| 7 | 0 | -7.8575E-02 | -1.0851E-02 | -2.6489E-02 | 1.4271E-03 | -2.6097E-10 | 0 | 0 |
| 8 | -40 | -9.716E-02 | -5.6079E-03 | 6.676E-03 | -3.656E-02 | -8.1389E-03 | 9.1601E-02 | -4.847E-02 |
| 9 | 1.6416 | -4.3991E-02 | -1.7664E-02 | 2.7241E-02 | 3.6468E-02 | -3.5812E-03 | -6.5876E-03 | 0 |
| 10 | -3.7855 | -4.9566E-02 | -1.4184E-02 | 1.2088E-01 | -5.2829E-02 | -1.0632E-02 | 4.8246E-03 | 4.011E-04 |
| 11 | -0.81718 | 1.3509E-01 | -3.7856E-02 | 1.7679E-02 | 8.4334E-03 | -3.2045E-03 | -2.5396E-03 | 8.1636E-04 |
| 12 | -31.624 | -1.2831E-01 | 7.0118E-02 | -4.1873E-02 | 2.0999E-02 | -5.8979E-03 | 8.2208E-04 | -4.4862E-05 |
| 13 | -9.1133 | -5.1858E-02 | 2.0398E-02 | -8.2739E-03 | 2.2506E-03 | -3.8544E-04 | 3.6567E-05 | -1.4339E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.34 | mm | 0.0507 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.07 | mm | 0.201 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.64 | mm | 0.0371 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 95.61 | mm | 0.765 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
