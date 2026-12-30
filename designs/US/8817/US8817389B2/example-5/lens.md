# Miniature camera lens, 4 elements, 4.21 mm, f/2.6

- lens: US8817389B2/example-5
- source: US8817389B2
- example: Example 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.6
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical lens assembly for
image taking". It has 4 elements and 8 aspheric surfaces. The focal length is 4.21 mm at f/2.6, with
a half field of 33.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.396 | 0.541 | 1.544 / 55.9 | element 1, asphere |
| 2 | 12.987 | 0.012 | air | asphere |
| 3 | infinity | 0.054 | air | stop |
| 4 | -21.882 | 0.24 | 1.640 / 23.3 | element 2, asphere |
| 5 | 5.468 | 0.982 | air | asphere |
| 6 | -1.327 | 0.488 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.938 | 0.03 | air | asphere |
| 8 | -96.154 | 0.983 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.053 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 11 | infinity | 0.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.21472 | -7.0134E-03 | 3.3523E-02 | -1.6331E-01 | 2.1611E-01 | -1.8981E-01 | 0 | 0 |
| 2 | 13.365 | -1.3245E-01 | 1.2273E-01 | -7.5352E-02 | -1.2271E-01 | 8.0174E-02 | 0 | 0 |
| 4 | 20 | -2.7741E-03 | 2.2929E-01 | -1.8507E-01 | -6.3417E-02 | 1.6503E-01 | 0 | 0 |
| 5 | -5.057 | 1.5294E-01 | 2.1296E-01 | -3.3739E-01 | 4.2148E-01 | -1.5564E-01 | 0 | 0 |
| 6 | -0.80936 | -4.148E-02 | -1.8101E-01 | 3.9674E-01 | -5.4309E-01 | 5.5613E-01 | -3.0714E-01 | 4.9077E-02 |
| 7 | -2.5573 | -1.6444E-01 | 3.2789E-02 | -3.5037E-03 | 3.5609E-02 | 1.4681E-04 | -1.7004E-02 | 4.6559E-03 |
| 8 | -20 | -6.4761E-02 | 2.9318E-02 | -4.6741E-03 | -1.9021E-03 | 1.6523E-04 | 1.1377E-04 | -1.1852E-05 |
| 9 | -13.381 | -5.6728E-02 | 1.8387E-02 | -5.8367E-03 | 1.0848E-03 | -1.1383E-04 | 2.3914E-06 | 2.1022E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
