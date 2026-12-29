# Camera lens, 4 elements, 10.689 mm

- lens: US10877245B2/example-1
- source: US10877245B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.689
- f_number: not given
- half_field_deg: 15.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements and 8 aspheric surfaces. The focal length is 10.689 mm, with a half field of 15.12
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 15.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.254501135 | 1.134841384 | 1.5441 / 56.11 | element 1, asphere |
| 2 | -152.590894 | 0.030001661 | air | asphere |
| 3 | 4.820975086 | 0.900080445 | 1.6349 / 23.97 | element 2, asphere |
| 4 | 2.048937542 | 0.960625226 | air | asphere |
| 5 | -2.46741293 | 0.817889534 | 1.6144 / 25.95 | element 3, asphere |
| 6 | -3.11220229 | 0.030892447 | air | asphere |
| 7 | 3.323254281 | 0.700000126 | 1.5441 / 56.11 | element 4, asphere |
| 8 | 5.614984106 | 0.967508944 | air | asphere |
| 9 | infinity | 0.11 | 1.5167 / 64.17 |  |
| 10 | infinity | 5.72105725 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.12247811 | -2.93087621E-03 | -6.03090776E-04 | -9.43451358E-05 | 1.54995264E-05 | -8.14345763E-06 | 0 |
| 2 | 0 | 3.08885231E-03 | -1.55177834E-03 | 1.35090893E-03 | -4.95921618E-04 | 6.88446582E-05 | 0 |
| 3 | 0 | -9.71881812E-03 | -7.75346961E-04 | 1.46983797E-03 | -5.84288723E-04 | 7.69230485E-05 | 0 |
| 4 | 0 | -1.67492903E-02 | 1.12149397E-03 | -2.38906969E-04 | 7.49703655E-04 | -2.0101295E-04 | 0 |
| 5 | 0 | 4.27481176E-02 | -1.87912212E-02 | 9.0278655E-03 | -1.54167364E-03 | 7.24405414E-07 | 1.22461623E-05 |
| 6 | 0 | 4.14217107E-03 | -2.67943122E-03 | 2.3875287E-03 | -5.79265734E-04 | 2.64231849E-06 | 9.64415333E-06 |
| 7 | 0 | -3.44593845E-02 | 6.49482597E-03 | -5.91158915E-04 | 2.84559575E-05 | -5.93158735E-05 | 0 |
| 8 | 0 | -1.23689361E-02 | -6.92154503E-04 | 7.76013714E-04 | -5.04688822E-05 | -5.27842068E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.6893 | mm | 0.0428 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
- Table 2 prints no F (A14) value for S7 and S8.
