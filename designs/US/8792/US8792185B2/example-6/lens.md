# Wide-angle lens, 5 elements, 2.68 mm, f/2.8

- lens: US8792185B2/example-6
- source: US8792185B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.8
- half_field_deg: 65.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 6 aspheric surfaces. The focal length is 2.68 mm at f/2.8, with a half field of 65.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 65.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.564 | 0.8 | 1.729 / 54.5 | element 1 |
| 2 | 2.498 | 2.49 | air |  |
| 3 | 5.455 | 3.314 | 1.804 / 46.5 | element 2 |
| 4 | -5.455 | 0.061 | air |  |
| 5 | infinity | 0.564 | air | stop |
| 6 | 5.975 | 0.35 | 1.640 / 23.3 | element 3, asphere |
| 7 | 1.724 | 0.096 | air | asphere |
| 8 | 2.981 | 1.513 | 1.535 / 56.3 | element 4, asphere |
| 9 | -2.413 | 1.112 | air | asphere |
| 10 | 2.785 | 0.4 | 1.640 / 23.3 | element 5, asphere |
| 11 | 1.846 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 4.743 | -1.4113E-01 | 6.1791E-02 | -4.2068E-02 | 3.2032E-02 | -2.2255E-02 | 4.6356E-03 |
| 7 | -3.832 | -1.0287E-01 | 6.0235E-02 | -2.6115E-02 | 6.9199E-03 | -1.3203E-03 | 0 |
| 8 | 1.7848 | -5.3489E-02 | -5.9874E-04 | 6.5279E-03 | -1.5507E-03 | 1.5094E-23 | 0 |
| 9 | -0.66885 | -2.7318E-02 | 1.4683E-02 | -1.3535E-02 | 9.0042E-03 | -3.4429E-03 | 6.2137E-04 |
| 10 | -13.762 | -9.0846E-02 | 5.9611E-03 | 4.126E-03 | -1.5998E-03 | 1.9995E-04 | 0 |
| 11 | -6.1581 | -7.7777E-02 | 1.8638E-02 | -2.9214E-03 | 2.4467E-04 | -5.3591E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
