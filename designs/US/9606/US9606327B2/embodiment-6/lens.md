# Wide-angle lens, 6 elements, 1.27 mm, f/2.61

- lens: US9606327B2/embodiment-6
- source: US9606327B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.27
- f_number: 2.61
- half_field_deg: 64
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, image capturing unit
and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.27 mm at
f/2.61, with a half field of 64 degrees.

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
- Half field: 64.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.096 | 0.243 | 1.514 / 56.8 | element 1, asphere |
| 2 | 4.757 | 0.703 | air | asphere |
| 3 | infinity | 0.001 | air | stop |
| 4 | 2.733 | 0.251 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.912 | 0.08 | air | asphere |
| 6 | 11.981 | 0.482 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.093 | 0.035 | air | asphere |
| 8 | 1.789 | 0.61 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.039 | 0.214 | air | asphere |
| 10 | -0.323 | 0.251 | 1.639 / 23.5 | element 5, asphere |
| 11 | -0.929 | 0.377 | air | asphere |
| 12 | 0.712 | 0.304 | 1.544 / 55.9 | element 6, asphere |
| 13 | 4.484 | 0.35 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.133 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 4.6865E-01 | -8.7283E-01 | 9.9566E-01 | -6.3322E-01 | 2.1027E-01 | -2.8561E-02 | 0 |
| 2 | -1.1526 | 6.1028E-01 | -1.6009E+00 | 2.391E+00 | -1.1434E+00 | 0 | 0 | 0 |
| 4 | -3.0646 | -6.7556E-01 | -9.4885E-01 | 1.1943E+01 | -8.7196E+01 | 0 | 0 | 0 |
| 5 | -45.893 | -1.3024E-02 | -2.1641E+00 | 1.2806E+01 | -3.4392E+01 | 1.0134E+01 | 0 | 0 |
| 6 | -1 | -1.9315E-01 | 3.0471E-01 | 6.8472E+00 | -2.0699E+01 | 1.6489E+01 | 0 | 0 |
| 7 | -0.80257 | -7.378E-01 | 3.2845E+00 | -1.0731E+01 | 1.7886E+01 | -9.0259E+00 | 0 | 0 |
| 8 | -30.728 | 2.2829E-01 | -4.9112E-01 | -7.3597E-02 | -5.9574E-02 | 0 | 0 | 0 |
| 9 | -0.94703 | 9.9629E-01 | -2.7344E+00 | 3.6892E+00 | -2.7094E+00 | 7.876E-01 | 0 | 0 |
| 10 | -2.254 | 1.2316E+00 | -2.7662E+00 | 3.8483E+00 | -3.0899E+00 | 1.5342E+00 | -5.7891E-01 | 0 |
| 11 | -1.8904 | 8.6212E-01 | -5.0033E-01 | 5.2698E-02 | 4.4307E-02 | -7.8459E-02 | 3.1326E-02 | 0 |
| 12 | -17.373 | 1.9364E+00 | -1.0311E+01 | 2.6273E+01 | -3.8289E+01 | 3.181E+01 | -1.407E+01 | 2.5677E+00 |
| 13 | -3.2389 | 6.3275E-01 | -3.1041E+00 | 7.5352E+00 | -9.9537E+00 | 7.1465E+00 | -2.6476E+00 | 3.9638E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.27 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.61 | mm | 0.0289 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.3 | mm | 0.0904 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.92 | mm | 0.00736 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.51 | mm | 0.0121 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
