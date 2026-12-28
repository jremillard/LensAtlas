# Camera lens, 4 elements, 12 mm, f/2.6

- lens: US11262530B2/example-9
- source: US11262530B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2.6
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens composed of five
optical elements". It has 4 elements and 10 aspheric surfaces. The focal length is 12 mm at f/2.6,
with a half field of 12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.01 | 1.3 | 1.544 / 55.86 | element 1, asphere |
| 3 | 64.3847 | 0.1723 | air | asphere |
| 4 | infinity | -0.1493 | air | stop |
| 5 | 16.4103 | 0.3317 | 1.661 / 20.37 | element 2, asphere |
| 6 | 5.2414 | 1.7822 | air | asphere |
| 7 | 4.671 | 0.657 | 1.535 / 55.66 | element 3, asphere |
| 8 | 3.4569 | 1.0017 | air | asphere |
| 9 | infinity | 0.3921 | 1.661 / 20.37 | asphere |
| 10 | infinity | 0.0506 | air | asphere |
| 11 | 7.1949 | 0.3 | 1.535 / 55.66 | element 4, asphere |
| 12 | 5.0957 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.0633 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.645754E-03 | 3.334878E-04 | -1.123926E-04 | -9.534742E-06 | 0 | 0 | 0 |
| 3 | 0 | -2.397643E-03 | 1.19493E-03 | -1.706964E-04 | -1.841871E-05 | 1.696436E-06 | 1.833963E-07 | 0 |
| 5 | 0 | 1.949896E-03 | -3.4021E-03 | 2.536343E-03 | -5.561909E-04 | 3.828115E-05 | 0 | 0 |
| 6 | -6.06 | 6.667911E-03 | 1.097536E-03 | -2.536546E-03 | 2.488786E-03 | -8.861881E-04 | 1.314407E-04 | -7.143206E-06 |
| 7 | 0 | -3.730951E-03 | -1.337562E-02 | 2.071262E-02 | -1.035053E-02 | 2.655671E-03 | -3.043226E-04 | 3.764424E-06 |
| 8 | 0 | -2.707631E-02 | 9.561404E-03 | -1.623249E-03 | 5.718394E-03 | -2.752446E-03 | 4.265143E-04 | 0 |
| 9 | 0 | -6.140554E-02 | 7.594958E-03 | -1.991526E-02 | 1.814284E-02 | -5.117449E-03 | -6.765266E-04 | 3.733183E-04 |
| 10 | 0 | -2.274131E-01 | 3.570964E-01 | -3.970538E-01 | 2.592511E-01 | -9.748865E-02 | 1.936763E-02 | -1.554972E-03 |
| 11 | 0 | -3.399072E-01 | 5.153713E-01 | -5.265244E-01 | 3.212605E-01 | -1.146055E-01 | 2.209945E-02 | -1.77357E-03 |
| 12 | -9 | -1.12262E-01 | 9.699879E-02 | -7.579951E-02 | 3.756514E-02 | -1.092058E-02 | 1.700749E-03 | -1.09903E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
