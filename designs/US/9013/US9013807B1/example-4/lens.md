# Miniature camera lens, 6 elements, 4.77 mm, f/2.08

- lens: US9013807B1/example-4
- source: US9013807B1
- example: Example 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 2.08
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
4.77 mm at f/2.08, with a half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.08 (focal length divided by entrance pupil diameter).
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.002 | air | stop |
| 2 | 4.878 | 0.893 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.744 | 0.062 | air | asphere |
| 4 | 2.959 | 0.225 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.496 | 0.632 | air | asphere |
| 6 | 88.752 | 0.65 | 1.544 / 55.9 | element 3, asphere |
| 7 | 88.670 | 0.288 | air | asphere |
| 8 | -5.157 | 0.689 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.959 | 0.1 | air | asphere |
| 10 | -0.855 | 0.265 | 1.632 / 23.4 | element 5, asphere |
| 11 | -1.121 | 0.124 | air | asphere |
| 12 | 4.226 | 0.632 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.163 | 1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.8811 | -1.0443E-02 | -1.3666E-02 | -5.7954E-03 | 1.2328E-02 | -1.1073E-02 | 2.8946E-03 |
| 3 | -20 | -2.9764E-02 | -2.4569E-02 | 1.1569E-02 | -1.8497E-04 | -2.6615E-03 | 7.0797E-04 |
| 4 | -19.484 | 6.7322E-03 | -1.1258E-02 | 4.2964E-03 | -3.2398E-03 | 2.0011E-03 | -3.5136E-04 |
| 5 | -7.3338 | 2.8978E-02 | -8.2659E-03 | 9.3716E-04 | -2.2782E-03 | 1.6124E-03 | -2.907E-04 |
| 6 | -20 | -3.7272E-02 | 6.5581E-03 | 5.9313E-03 | -9.4282E-04 | -1.7093E-05 | 0 |
| 7 | 3 | -2.9647E-02 | -4.8735E-03 | 1.699E-03 | -7.6413E-04 | 3.6007E-04 | 0 |
| 8 | -11.005 | 1.9504E-02 | -4.7631E-03 | -4.2898E-03 | 1.7401E-03 | -2.4335E-04 | 7.6975E-06 |
| 9 | -3.2958 | 1.6634E-02 | -4.6373E-04 | 9.4314E-05 | 7.2497E-06 | 9.5942E-06 | 0 |
| 10 | -3.3264 | 2.5057E-02 | 2.9248E-04 | 8.016E-05 | 4.852E-05 | -1.8129E-05 | 0 |
| 11 | -4.018 | -8.7835E-03 | 1.1656E-02 | -1.7779E-03 | 2.6538E-04 | -4.9482E-05 | 3.2003E-06 |
| 12 | -1 | -5.4704E-02 | 4.2411E-03 | 3.6467E-04 | -5.1759E-05 | -2.6529E-06 | 4.1506E-07 |
| 13 | -4.7185 | -3.0035E-02 | 4.3927E-03 | -4.7339E-04 | 2.4138E-05 | -1.1333E-07 | -3.8761E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.0191 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
