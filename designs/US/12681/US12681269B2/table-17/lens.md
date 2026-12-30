# Miniature camera lens, 9 elements, 6.7057 mm, f/1.5

- lens: US12681269B2/table-17
- source: US12681269B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7057
- f_number: 1.5
- half_field_deg: 40.6075
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.7057 mm at f/1.5, with a
half field of 40.6075 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 40.6075 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.020 | 1.189 | 1.544 / 55.99 | element 1, asphere |
| 2 | 12.853 | 0.101 | air | asphere |
| 3 | 4.048 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | 2.838 | 0.512 | air | asphere |
| 5 | 7.412 | 0.392 | 1.544 / 55.99 | element 3, asphere |
| 6 | 7.706 | 0.11 | air | asphere |
| 7 | 8.404 | 0.25 | 1.544 / 55.99 | element 4, asphere |
| 8 | 19.266 | 0.485 | air | asphere |
| 9 | 23.361 | 0.358 | 1.671 / 19.24 | element 5, asphere |
| 10 | 23.217 | 0.196 | air | asphere |
| 11 | 159.283 | 0.33 | 1.544 / 55.99 | element 6, asphere |
| 12 | -71.023 | 0.434 | air | asphere |
| 13 | 6.690 | 0.365 | 1.614 / 25.94 | element 7, asphere |
| 14 | 2.966 | 0.149 | air | asphere |
| 15 | 2.234 | 0.616 | 1.567 / 37.40 | element 8, asphere |
| 16 | 8.830 | 0.771 | air | asphere |
| 17 | 5.778 | 0.429 | 1.535 / 55.74 | element 9, asphere |
| 18 | 2.154 | 0.302 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.786 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.709 | 2.754E-03 | -6.168E-04 | 3.921E-03 | -6.914E-03 | 6.726E-03 | -4.105E-03 | 1.665E-03 | -4.611E-04 | 8.75E-05 | -1.121E-05 | 9.311E-07 | -4.595E-08 | 1.102E-09 | -6.059E-12 |
| 2 | -11.412 | -1.862E-02 | 3.328E-02 | -4.671E-02 | 5.517E-02 | -5.113E-02 | 3.532E-02 | -1.79E-02 | 6.628E-03 | -1.784E-03 | 3.447E-04 | -4.647E-05 | 4.146E-06 | -2.198E-07 | 5.24E-09 |
| 3 | -11.778 | -2.952E-02 | 4.4E-02 | -5.573E-02 | 6.607E-02 | -6.403E-02 | 4.608E-02 | -2.397E-02 | 8.973E-03 | -2.409E-03 | 4.576E-04 | -5.985E-05 | 5.108E-06 | -2.555E-07 | 5.669E-09 |
| 4 | -4.027 | -2.041E-02 | 3.3E-02 | -4.873E-02 | 8.396E-02 | -1.235E-01 | 1.37E-01 | -1.122E-01 | 6.742E-02 | -2.949E-02 | 9.229E-03 | -2.004E-03 | 2.856E-04 | -2.394E-05 | 8.917E-07 |
| 5 | -21.406 | -1.184E-02 | 2.722E-02 | -6.929E-02 | 1.224E-01 | -1.516E-01 | 1.333E-01 | -8.467E-02 | 3.93E-02 | -1.337E-02 | 3.308E-03 | -5.815E-04 | 6.889E-05 | -4.927E-06 | 1.601E-07 |
| 6 | -81.677 | 1.337E-03 | -4.514E-02 | 1.787E-01 | -4.761E-01 | 8.351E-01 | -1.012E+00 | 8.732E-01 | -5.438E-01 | 2.453E-01 | -7.934E-02 | 1.794E-02 | -2.69E-03 | 2.403E-04 | -9.682E-06 |
| 7 | -67.69 | -1.249E-03 | -8.927E-03 | 1.213E-02 | -1.229E-02 | -1.197E-03 | 1.834E-02 | -2.404E-02 | 1.726E-02 | -7.906E-03 | 2.412E-03 | -4.897E-04 | 6.351E-05 | -4.741E-06 | 1.534E-07 |
| 8 | 53.622 | -1.301E-02 | 6.283E-03 | 2.415E-02 | -1.446E-01 | 3.343E-01 | -4.6E-01 | 4.198E-01 | -2.657E-01 | 1.187E-01 | -3.732E-02 | 8.09E-03 | -1.151E-03 | 9.669E-05 | -3.637E-06 |
| 9 | 0 | -3.554E-02 | 6.505E-02 | -1.485E-01 | 2.074E-01 | -1.781E-01 | 8.474E-02 | -7.159E-03 | -1.871E-02 | 1.384E-02 | -5.204E-03 | 1.199E-03 | -1.706E-04 | 1.383E-05 | -4.894E-07 |
| 10 | 0 | -1.508E-02 | 1.082E-02 | -2.756E-02 | 2.662E-02 | -6.86E-03 | -1.039E-02 | 1.326E-02 | -7.914E-03 | 2.951E-03 | -7.306E-04 | 1.203E-04 | -1.267E-05 | 7.72E-07 | -2.067E-08 |
| 11 | 95.977 | 1.962E-02 | -5.444E-03 | -3.902E-02 | 6.475E-02 | -5.68E-02 | 3.267E-02 | -1.312E-02 | 3.76E-03 | -7.712E-04 | 1.121E-04 | -1.125E-05 | 7.396E-07 | -2.863E-08 | 4.939E-10 |
| 12 | 98.738 | 1.291E-02 | 2.613E-03 | -3.435E-02 | 4.176E-02 | -2.827E-02 | 1.247E-02 | -3.764E-03 | 7.892E-04 | -1.146E-04 | 1.132E-05 | -7.375E-07 | 3.016E-08 | -7.171E-10 | 8.371E-12 |
| 13 | 0 | -4.961E-02 | 6.166E-02 | -5.698E-02 | 3.702E-02 | -1.752E-02 | 6.195E-03 | -1.673E-03 | 3.453E-04 | -5.37E-05 | 6.129E-06 | -4.936E-07 | 2.637E-08 | -8.348E-10 | 1.181E-11 |
| 14 | -22.217 | -5.712E-02 | 3.313E-02 | -1.261E-02 | 1.786E-03 | 1.166E-03 | -8.649E-04 | 2.854E-04 | -5.792E-05 | 7.828E-06 | -7.2E-07 | 4.464E-08 | -1.787E-09 | 4.174E-11 | -4.321E-13 |
| 15 | -7.771 | 8.226E-03 | -1.857E-02 | 1.195E-02 | -6.598E-03 | 2.629E-03 | -7.547E-04 | 1.557E-04 | -2.293E-05 | 2.398E-06 | -1.765E-07 | 8.94E-09 | -2.968E-10 | 5.819E-12 | -5.11E-14 |
| 16 | -92.387 | 6.585E-02 | -4.235E-02 | 1.741E-02 | -5.507E-03 | 1.273E-03 | -2.113E-04 | 2.517E-05 | -2.15E-06 | 1.314E-07 | -5.68E-09 | 1.695E-10 | -3.317E-12 | 3.834E-14 | -1.983E-16 |
| 17 | -27.005 | -7.747E-02 | 1.367E-02 | 1.589E-03 | -1.194E-03 | 2.619E-04 | -3.369E-05 | 2.89E-06 | -1.734E-07 | 7.399E-09 | -2.238E-10 | 4.69E-12 | -6.475E-14 | 5.295E-16 | -1.942E-18 |
| 18 | -7.204 | -4.33E-02 | 5.999E-03 | 1.216E-03 | -7.715E-04 | 1.721E-04 | -2.237E-05 | 1.898E-06 | -1.101E-07 | 4.447E-09 | -1.25E-10 | 2.399E-12 | -2.993E-14 | 2.187E-16 | -7.088E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7057 | mm | 0.0268 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
