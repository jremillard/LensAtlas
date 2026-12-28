# Miniature camera lens, 5 elements, 5.03 mm, f/2.48

- lens: US10578838B2/embodiment-10
- source: US10578838B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.03
- f_number: 2.48
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.03 mm at f/2.48, with a half field of 32.7 degrees.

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
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.466 | air | stop |
| 2 | 1.403 | 0.617 | 1.545 / 56.1 | element 1, asphere |
| 3 | 8.576 | 0.157 | air | asphere |
| 4 | -9.673 | 0.241 | 1.681 / 18.7 | element 2, asphere |
| 5 | 8.841 | 0.179 | air | asphere |
| 6 | infinity | 0.168 | air |  |
| 7 | -7.272 | 0.518 | 1.681 / 18.7 | element 3, asphere |
| 8 | -7.665 | 0.732 | air | asphere |
| 9 | 41.31 | 0.3 | 1.58 / 36 | element 4, asphere |
| 10 | -10.666 | 1.066 | air | asphere |
| 11 | -1.944 | 0.3 | 1.544 / 56 | element 5, asphere |
| 12 | -23.71 | 0.3 | air | asphere |
| 13 | infinity | 0.175 | 1.517 / 64.2 |  |
| 14 | infinity | 0.228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.67308 | -5.045E-02 | 3.4757E-01 | -2.5578E+00 | 1.039E+01 | -2.5793E+01 | 3.9517E+01 | -3.655E+01 |
| 3 | 4.5259 | 1.8966E-03 | 6.4837E-02 | 1.4171E-01 | -2.0035E+00 | 8.7597E+00 | -1.953E+01 | 2.4154E+01 |
| 4 | 87.41 | 6.3785E-02 | -2.3738E-02 | 9.8227E-01 | -4.9333E+00 | 1.4545E+01 | -2.6128E+01 | 2.8133E+01 |
| 5 | -55.889 | 2.306E-02 | 5.4104E-01 | -3.3666E+00 | 1.57E+01 | -4.5253E+01 | 8.1585E+01 | -8.867E+01 |
| 7 | 0 | -1.333E-01 | -1.7177E-01 | 1.1939E+00 | -3.6239E+00 | 5.8536E+00 | -2.4967E+00 | -5.9451E+00 |
| 8 | -99 | -1.5625E-01 | 1.0797E-01 | -1.8542E-01 | 2.9449E-01 | -7.4939E-02 | -4.0076E-01 | 6.1679E-01 |
| 9 | 17.298 | -9.2485E-02 | 1.5448E-02 | -3.7471E-01 | 8.0689E-01 | -9.97E-01 | 7.7918E-01 | -3.6394E-01 |
| 10 | 1.6315 | 8.2599E-03 | -1.2E-01 | 8.8136E-02 | -7.2622E-02 | 6.8856E-02 | -3.8509E-02 | 1.1427E-02 |
| 11 | -1.2905 | 9.6972E-03 | 3.5604E-02 | -6.4835E-02 | 4.9006E-02 | -1.961E-02 | 4.5169E-03 | -6.0257E-04 |
| 12 | 0 | -4.8287E-02 | 4.9841E-02 | -4.7084E-02 | 2.6281E-02 | -9.0017E-03 | 1.9342E-03 | -2.5511E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.8721E+01 | -4.0893E+00 |
| 3 | -1.5621E+01 | 4.0545E+00 |
| 4 | -1.6586E+01 | 3.9871E+00 |
| 5 | 5.3336E+01 | -1.3839E+01 |
| 7 | 9.1862E+00 | -4.0114E+00 |
| 8 | -3.6263E-01 | 7.6957E-02 |
| 9 | 9.1548E-02 | -9.4823E-03 |
| 10 | -1.6973E-03 | 9.888E-05 |
| 11 | 4.3324E-05 | -1.2996E-06 |
| 12 | 1.8828E-05 | -5.9195E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.03 | mm | 0.0201 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.75 | mm | 0.054 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -447.38 | mm | 3.58 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.65 | mm | 0.117 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.91 | mm | 0.0313 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
