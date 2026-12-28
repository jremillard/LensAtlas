# Camera lens, 4 elements, 12 mm, f/2.8

- lens: US11262530B2/example-7
- source: US11262530B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2.8
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens composed of five
optical elements". It has 4 elements and 10 aspheric surfaces. The focal length is 12 mm at f/2.8,
with a half field of 12.5 degrees.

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
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.5988 | 1.316 | 1.553 / 71.68 | element 1, asphere |
| 3 | 22.5576 | 0.2165 | air | asphere |
| 4 | infinity | -0.1724 | air | stop |
| 5 | 11.2633 | 0.3 | 1.661 / 20.37 | element 2, asphere |
| 6 | 5.0332 | 1.7232 | air | asphere |
| 7 | -16.6134 | 0.3 | 1.535 / 55.66 | element 3, asphere |
| 8 | 6.5581 | 0.7588 | air | asphere |
| 9 | infinity | 0.4182 | 1.661 / 20.37 | asphere |
| 10 | infinity | 0.05 | air | asphere |
| 11 | 11.1757 | 0.3 | 1.535 / 55.66 | element 4, asphere |
| 12 | 11.6989 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.1201 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.43441E-04 | -1.870464E-04 | -6.04937E-05 | -2.762434E-06 | 0 | 0 | 0 |
| 3 | 0 | -1.087279E-03 | 1.481661E-03 | -1.293384E-04 | -1.702788E-05 | -2.293318E-07 | -8.741376E-08 | 0 |
| 5 | 0 | -2.04845E-02 | 1.888627E-02 | -5.96878E-03 | 1.114569E-03 | -1.056511E-04 | 0 | 0 |
| 6 | -6.06 | -1.874233E-02 | 3.05713E-02 | -1.715101E-02 | 7.847718E-03 | -2.524851E-03 | 4.765406E-04 | -4.134003E-05 |
| 7 | 0 | -6.282669E-02 | 2.397201E-02 | 1.134866E-01 | -1.743152E-01 | 1.105866E-01 | -3.346821E-02 | 3.912551E-03 |
| 8 | 0 | -1.087712E-01 | 1.642859E-01 | -9.403562E-02 | 1.692484E-02 | 5.545004E-03 | -1.814042E-03 | 0 |
| 9 | 0 | -8.393551E-02 | 7.877161E-02 | -2.710897E-02 | -3.144692E-02 | 1.807658E-02 | -1.680778E-03 | -1.945994E-04 |
| 10 | 0 | -3.315159E-01 | 5.997724E-01 | -5.723663E-01 | 2.862533E-01 | -7.702218E-02 | 9.99518E-03 | -3.901168E-04 |
| 11 | 0 | -4.270176E-01 | 7.255711E-01 | -7.192553E-01 | 4.264328E-01 | -1.468955E-01 | 2.70811E-02 | -2.061903E-03 |
| 12 | -9 | -9.341958E-02 | 7.026835E-02 | -5.444581E-02 | 4.016551E-02 | -1.790453E-02 | 3.988995E-03 | -3.445289E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.5 deg | 2.62 | mm | 0.0524 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.71119): ih 2.62 is the same nominal sensor value in every
  example; the printed data at ω 12.5 give 2.71 (distortion).
