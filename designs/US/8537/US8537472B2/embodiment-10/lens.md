# Miniature camera lens, 5 elements, 3.59 mm, f/2.45

- lens: US8537472B2/embodiment-10
- source: US8537472B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.45
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.59 mm at f/2.45, with a
half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5516 | 0.406 | 1.544 / 55.9 | element 1, asphere |
| 2 | -24.4893 | -0.01 | air | asphere |
| 3 | infinity | 0.677 | air | stop |
| 4 | 3.8338 | 0.33 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.94277 | 0.135 | air | asphere |
| 6 | -17.6991 | 0.3 | 1.64 / 23.3 | element 3, asphere |
| 7 | 7.5547 | 0.135 | air | asphere |
| 8 | 10.923 | 1.312 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.73274 | 0.057 | air | asphere |
| 10 | 4.0931 | 0.425 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.62603 | 0.9 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.18425 | -4.60734E-02 | 3.41124E-02 | -2.56412E-01 | 5.31515E-01 | -6.21989E-01 | 2.83321E-01 |
| 2 | -1 | -7.70708E-02 | 5.6457E-02 | -7.16291E-01 | 2.80501E+00 | -5.00942E+00 | 3.27789E+00 |
| 4 | -1 | -2.09209E-01 | 1.16666E-02 | -3.89221E-02 | 5.64413E-02 | -2.33985E-01 | 1.93744E-01 |
| 5 | -1 | -2.15648E-01 | -4.28266E-02 | -7.15111E-03 | -2.64954E-02 | 2.67664E-02 | 1.50937E-02 |
| 6 | -20 | -2.81577E-02 | -6.06236E-02 | -4.823E-02 | 4.92862E-02 | 3.45365E-02 | -2.06003E-02 |
| 7 | -15.828 | 5.51189E-03 | 1.70517E-02 | -1.74431E-02 | 4.72421E-03 | -3.51883E-03 | 1.23652E-03 |
| 8 | -1 | 3.8269E-03 | 1.12619E-02 | -2.00925E-02 | 1.44161E-02 | -5.9454E-03 | 1.00213E-03 |
| 9 | -4.15836 | -9.87627E-02 | 3.8472E-02 | -1.25299E-02 | 5.39862E-03 | 1.15447E-05 | -1.66892E-04 |
| 10 | -1 | -1.05404E-01 | -1.92434E-02 | 2.54403E-02 | -6.85457E-03 | 4.2034E-05 | 1.63433E-04 |
| 11 | -4.40987 | -7.06235E-02 | 1.50463E-02 | -2.4681E-03 | 2.71935E-04 | -5.04412E-05 | 7.14984E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.73 | mm | 0.0458 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.13 | mm | 0.185 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.24 | mm | 0.0659 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.42 | mm | 0.0114 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
