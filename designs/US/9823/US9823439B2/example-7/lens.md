# Miniature camera lens, 5 elements, 4.015 mm, f/2.09

- lens: US9823439B2/example-7
- source: US9823439B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.015
- f_number: 2.09
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.015 mm at f/2.09, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.306 | air | stop |
| 2 | 1.452 | 0.607 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 6.566 | 0.05 | air | asphere |
| 4 | 13.775 | 0.235 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 3.959 | 0.407 | air | asphere |
| 6 | -49.023 | 0.305 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -21.904 | 0.56 | air | asphere |
| 8 | 70.555 | 0.652 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -2.233 | 0.075 | air | asphere |
| 10 | 5.936 | 0.59 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.176 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.463 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.249 | 4.231E-02 | 3.863E-02 | -8.581E-02 | 8.593E-02 | -4.355E-02 | -2.169E-02 | 0 |
| 3 | 0 | -2.284E-01 | 8.173E-02 | 6.825E-01 | -1.465E+00 | 1.174E+00 | -4.016E-01 | 3.596E-02 |
| 4 | 0 | -2.614E-01 | 3.963E-01 | 3.717E-01 | -1.309E+00 | 1.151E+00 | -2.889E-01 | -4.053E-02 |
| 5 | -7.564 | -4.462E-02 | 4.093E-01 | -8.499E-01 | 2.844E+00 | -5.997E+00 | 6.432E+00 | -2.624E+00 |
| 6 | 0 | -2.381E-01 | 1.645E-01 | -1.075E+00 | 3.678E+00 | -6.391E+00 | 5.54E+00 | -1.804E+00 |
| 7 | 0 | -2E-01 | 8.782E-02 | -5.079E-01 | 1.357E+00 | -1.787E+00 | 1.198E+00 | -3.057E-01 |
| 8 | -79.02 | 1.344E-01 | -1.837E-01 | 6.909E-02 | 6.828E-03 | -2.225E-02 | 8.952E-03 | -1.105E-03 |
| 9 | -7.175 | 3.241E-01 | -3.337E-01 | 1.834E-01 | -6.513E-02 | 1.433E-02 | -1.731E-03 | 8.645E-05 |
| 10 | 0 | -7.699E-02 | -4.928E-02 | 4.321E-02 | -1.258E-02 | 1.807E-03 | -1.275E-04 | 3.433E-06 |
| 11 | -6.465 | -8.796E-02 | 3.043E-02 | -9.774E-03 | 2.054E-03 | -2.336E-04 | 1.158E-05 | -9.435E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.015 | mm | 0.0161 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
