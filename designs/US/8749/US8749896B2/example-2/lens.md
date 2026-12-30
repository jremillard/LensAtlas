# Miniature camera lens, 6 elements, 4.356 mm, f/2.43

- lens: US8749896B2/example-2
- source: US8749896B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.356
- f_number: 2.43
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
provided with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.356 mm at f/2.43, with a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.149 | air | stop |
| 2 | 1.7448 | 0.609 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 6.0663 | 0.234 | air | asphere |
| 4 | 7.2212 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.5927 | 0.108 | air | asphere |
| 6 | 3.8231 | 0.356 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 12.0343 | 0.397 | air | asphere |
| 8 | -16.7344 | 0.4 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -3.4533 | 0.22 | air | asphere |
| 10 | 13.9817 | 0.4 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 12.7063 | 0.464 | air | asphere |
| 12 | 2.7467 | 0.542 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.2061 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.168 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.3085377 | -7.570584E-03 | 4.890039E-02 | -1.752522E-01 | 4.452969E-01 | -6.264332E-01 | 3.919563E-01 | 6.030987E-03 | -8.588705E-02 |
| 3 | 5.264315 | 5.465748E-03 | -9.269472E-02 | 1.50055E-01 | -3.124034E-01 | 3.604338E-01 | -2.60248E-01 | 1.151428E-01 | -5.174344E-02 |
| 4 | 9.07891 | 3.394781E-02 | -4.979112E-01 | 1.526997E+00 | -3.584034E+00 | 4.984825E+00 | -3.878992E+00 | 1.416695E+00 | -1.46361E-01 |
| 5 | -41.12633 | 8.178875E-02 | -4.078194E-01 | 1.652141E+00 | -3.799419E+00 | 4.921225E+00 | -3.504389E+00 | 1.241088E+00 | -1.673115E-01 |
| 6 | -6.709908 | -2.50397E-02 | -8.393308E-02 | -2.107402E-01 | 8.695287E-01 | -1.169459E+00 | 8.394464E-01 | -2.801309E-01 | 2.062801E-02 |
| 7 | -38.3281 | -1.194417E-01 | 5.921169E-01 | -2.412483E+00 | 4.930572E+00 | -5.873903E+00 | 4.189869E+00 | -1.742016E+00 | 3.608631E-01 |
| 8 | 48.18172 | 6.354787E-02 | -2.900617E-01 | 3.198083E-01 | -2.848727E-01 | 3.025874E-01 | -2.063256E-01 | 4.385837E-02 | 1.79271E-03 |
| 9 | -19.49797 | 6.326892E-02 | -2.394112E-01 | -1.00287E-01 | 4.432884E-01 | -3.311444E-01 | 1.740103E-01 | -8.109733E-02 | 1.698732E-02 |
| 10 | 30.90189 | 6.266985E-02 | -1.741147E-01 | -2.390268E-04 | 6.488639E-02 | -2.910872E-03 | -1.006659E-02 | 3.526014E-04 | 5.456671E-04 |
| 11 | -6.511843 | -2.026717E-03 | -3.565721E-02 | -5.443728E-02 | 2.80918E-02 | 1.430033E-02 | -6.339921E-03 | -1.061793E-03 | 4.506182E-04 |
| 12 | -4.236122 | -2.456299E-03 | -4.431752E-01 | 2.804292E-01 | -1.299963E-02 | -4.369352E-02 | 2.224311E-02 | -5.498605E-03 | 5.630022E-04 |
| 13 | -4.623014 | -2.00858E-02 | -2.136047E-01 | 2.027794E-01 | -7.408671E-02 | 2.473803E-03 | 7.220409E-03 | -2.403002E-03 | 2.535156E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.356 | mm | 0.0174 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- A5 of surface 12 is printed as 2.604292E-01. With 2.804292E-01, one digit different, the blur over
  the whole field falls from 137 to 5 micrometers, so that value is used here.
