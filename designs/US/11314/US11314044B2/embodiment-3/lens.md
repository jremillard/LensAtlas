# Wide-angle lens, 6 elements, 3.184 mm, f/2.03

- lens: US11314044B2/embodiment-3
- source: US11314044B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.184
- f_number: 2.03
- half_field_deg: 45.42
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.184 mm at f/2.03, with a half field of
45.42 degrees.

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
- Half field: 45.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop in the patent, stop |
| 2 | 6.408 | 0.279 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 9.144 | 0.034 | air | 2 in the patent, asphere |
| 4 | 2.106 | 0.522 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -10.406 | 0.169 | air | 4 in the patent, asphere |
| 6 | 30.235 | 0.216 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 4.351 | 0.331 | air | 6 in the patent, asphere |
| 8 | -3.248 | 0.399 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.932 | 0.129 | air | 8 in the patent, asphere |
| 10 | -0.78 | 0.295 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.11 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.018 | 0.854 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.025 | 1.031 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -12.642 | -1.4063E-01 | -5.5308E-02 | 8.1417E-02 | 1.2996E-01 | -8.8597E-01 | 1.4696E+00 | -8.2012E-01 |
| 3 | -131.24 | -2.9654E-01 | 2.2757E-01 | -1.7108E-01 | -4.7036E-02 | 3.3895E-01 | -4.4597E-01 | 2.0719E-01 |
| 4 | -8.0008 | -2.1237E-02 | 1.2021E-01 | -1.2646E-01 | -9.9472E-02 | 1.0918E-02 | 6.7237E-02 | -8.6007E-02 |
| 5 | 33.147 | -1.829E-02 | -1.0389E-01 | -1.9177E-01 | 1.7413E-01 | 1.0717E-02 | -4.6448E-03 | -4.0236E-02 |
| 6 | 145.09 | -1.3682E-01 | -1.3267E-01 | -6.3087E-02 | 2.3162E-01 | 1.7829E-01 | -6.9756E-02 | -1.0032E-01 |
| 7 | 2.7553 | -5.3566E-02 | -7.4142E-02 | 2.2245E-02 | 8.351E-02 | 1.7696E-02 | -4.4719E-02 | 2.7357E-02 |
| 8 | -1.5152 | -1.2076E-01 | 3.0872E-02 | 1.2118E-02 | -4.6404E-02 | -2.6928E-02 | 8.0599E-02 | -1.0293E-03 |
| 9 | 1.5323 | -1.0737E-01 | 5.7475E-02 | 2.689E-02 | 1.0766E-02 | 1.3236E-02 | 5.6167E-03 | -3.2856E-03 |
| 10 | -5.8648 | -2.9311E-03 | 4.7022E-03 | 9.3057E-03 | -1.7884E-03 | -5.3356E-03 | -1.812E-03 | 9.8925E-04 |
| 11 | -3.7003 | 4.5365E-02 | -1.6724E-02 | -1.4904E-03 | 3.1169E-04 | 1.6387E-04 | 2.9909E-05 | -5.1681E-05 |
| 12 | -6.7235 | -7.2767E-02 | 1.1013E-02 | 1.2577E-04 | -4.5119E-05 | -5.4323E-06 | -2.0622E-06 | 3.2304E-07 |
| 13 | -4.3094 | -3.9254E-02 | 7.0198E-03 | -9.4416E-04 | 5.2426E-05 | -5.36E-07 | -7.7762E-08 | 7.85E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.184 | mm | 0.0127 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.42 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
