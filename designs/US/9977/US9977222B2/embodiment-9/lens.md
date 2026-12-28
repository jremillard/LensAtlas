# Miniature camera lens, 6 elements, 3.89 mm, f/2.28

- lens: US9977222B2/embodiment-9
- source: US9977222B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.28
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.89 mm at f/2.28, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.246 | air | stop |
| 2 | 1.481 | 0.495 | 1.545 / 56.1 | element 1, asphere |
| 3 | 21.556 | 0.055 | air | asphere |
| 4 | 6.901 | 0.2 | 1.633 / 23.4 | element 2, asphere |
| 5 | 2.468 | 0.322 | air | asphere |
| 6 | 12.76 | 0.334 | 1.545 / 56.1 | element 3, asphere |
| 7 | -18.401 | 0.229 | air | asphere |
| 8 | -2.628 | 0.325 | 1.66 / 20.4 | element 4, asphere |
| 9 | -3.171 | 0.192 | air | asphere |
| 10 | 5.691 | 0.505 | 1.545 / 56.1 | element 5, asphere |
| 11 | 4.238 | 0.208 | air | asphere |
| 12 | 1.826 | 0.683 | 1.545 / 56.1 | element 6, asphere |
| 13 | 1.434 | 0.5 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.407 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.22657 | 4.4458E-03 | 8.4689E-03 | 1.1479E-02 | -1.8157E-01 | 3.1603E-01 | -2.3433E-01 | 0 |
| 3 | 89.806 | -1.4976E-01 | 5.6075E-01 | -1.3307E+00 | 1.9355E+00 | -1.7568E+00 | 6.4059E-01 | 0 |
| 4 | 8.222 | -2.5511E-01 | 1.003E+00 | -2.3088E+00 | 3.6908E+00 | -3.4439E+00 | 1.3251E+00 | 0 |
| 5 | 0.67332 | -1.5952E-01 | 5.6011E-01 | -1.005E+00 | 1.2813E+00 | -5.5162E-01 | -7.7341E-02 | 0 |
| 6 | 31.334 | -1.4976E-01 | -1.3201E-01 | 7.1474E-01 | -1.9848E+00 | 2.8128E+00 | -1.3102E+00 | 0 |
| 7 | 69.002 | -1.602E-01 | -1.9698E-02 | 2.626E-01 | -5.8318E-01 | 6.3839E-01 | -1.6825E-01 | -3.4739E-02 |
| 8 | 4.7153 | -9.0443E-02 | 2.1192E-01 | 5.5814E-04 | -9.2947E-02 | 6.1418E-02 | -1.2485E-02 | 0 |
| 9 | -3.4985 | -7.6072E-02 | 6.6048E-03 | 1.8485E-01 | -1.8491E-01 | 9.3621E-02 | -3.1779E-02 | 5.3715E-03 |
| 10 | 5.2549 | 9.128E-02 | -2.9622E-01 | 3.1878E-01 | -2.4621E-01 | 1.2098E-01 | -3.3011E-02 | 3.7773E-03 |
| 11 | -82.386 | 1.1323E-01 | -1.2814E-01 | 6.3796E-02 | -2.2121E-02 | 5.1664E-03 | -7.2933E-04 | 4.5865E-05 |
| 12 | -2.0004 | -3.1315E-01 | 1.9848E-01 | -9.1872E-02 | 2.7334E-02 | -4.7058E-03 | 4.2811E-04 | -1.6007E-05 |
| 13 | -1.0205 | -2.7083E-01 | 1.3981E-01 | -5.7565E-02 | 1.4998E-02 | -2.3034E-03 | 1.918E-04 | -6.6755E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.18 | mm | 0.0494 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.88 | mm | 0.111 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -30.52 | mm | 0.244 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -34.71 | mm | 0.278 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -31.87 | mm | 0.255 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
