# Miniature camera lens, 5 elements, 3.74 mm, f/2.02

- lens: US8885269B2/example-18
- source: US8885269B2
- example: Example 18, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.74 mm
at f/2.02.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.179 behind surface 1, as printed in the patent.
- F-number 2.02 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8356 | 0.683 | 1.53391 / 55.89 | element 1, asphere |
| 2 | 6.8415 | 0.245 | air | asphere |
| 3 | 6.5563 | 0.4 | 1.63351 / 23.63 | element 2, asphere |
| 4 | 3.1632 | 0.315 | air | asphere |
| 5 | 6.6465 | 0.496 | 1.53391 / 55.89 | element 3, asphere |
| 6 | 3.7165 | 0.215 | air | asphere |
| 7 | 2.5900 | 0.705 | 1.53391 / 55.89 | element 4, asphere |
| 8 | -2.3105 | 0.203 | air | asphere |
| 9 | 2.4271 | 0.425 | 1.53391 / 55.89 | element 5, asphere |
| 10 | 0.8675 | 0.5 | air | asphere |
| 11 | infinity | 0.25 | 1.51633 / 64.14 | filter or cover glass |
| 12 | infinity | 0.431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.542962 | -1.97326E-02 | 2.124785E-01 | -1.190014E+00 | 2.900481E+00 | -2.385774E+00 | -3.185912E+00 | 7.099E+00 | -2.312952E+00 | -1.381266E+00 | -4.370543E-01 | -8.88041E+00 | 1.902077E+01 | -1.68691E+01 | 6.108397E+00 | -7.128207E-01 |
| 2 | 10.12978 | -3.327331E-02 | 7.410108E-02 | 4.586221E-01 | -6.572895E+00 | 2.668532E+01 | -5.431999E+01 | 5.02286E+01 | 4.713172E+00 | -4.042986E+01 | 1.957055E-01 | 2.106042E+01 | 5.614222E+01 | -1.19999E+02 | 8.113726E+01 | -1.944903E+01 |
| 3 | -27.26654 | 1.183971E-02 | -2.491098E-01 | 7.259651E-01 | -1.705528E+00 | -2.997139E-01 | 8.641394E+00 | -1.204682E+01 | -5.634465E+00 | 2.106773E+01 | -2.490589E-02 | -2.322035E+01 | 5.925897E+00 | 1.746616E+01 | -1.369104E+01 | 2.904691E+00 |
| 4 | -12.10582 | -6.537019E-03 | -1.210622E-01 | 5.623439E-01 | -1.089005E+00 | -2.364997E-01 | 4.096733E+00 | -5.795269E+00 | 2.456346E+00 | -9.454539E-01 | 3.977295E+00 | -2.538743E+00 | -2.962665E+00 | 5.881573E+00 | -2.726892E+00 | 4.254902E-01 |
| 5 | 6.122449 | -9.365376E-02 | 1.241584E-01 | -3.020487E-01 | 4.671178E-02 | 7.563306E-01 | -7.770373E-01 | -2.554666E-01 | 4.390714E-01 | 1.761107E-01 | 2.513424E-02 | -3.772583E-01 | 3.417727E-02 | 2.097638E-01 | -8.977572E-02 | 4.111284E-03 |
| 6 | -88.489873 | 1.66435E-02 | -4.346837E-01 | 9.946618E-01 | -1.66278E+00 | 1.779445E+00 | -1.625558E+00 | 1.57786E+00 | -1.164601E+00 | 7.176399E-01 | -8.30037E-01 | 7.778219E-01 | -1.813972E-01 | -1.967898E-01 | 1.350282E-01 | -2.460989E-02 |
| 7 | -27.7523 | 3.285429E-02 | -1.034508E-01 | 2.565694E-01 | -2.111134E-01 | -7.678264E-02 | 1.073418E-01 | 3.874581E-02 | -3.016021E-02 | -2.695825E-02 | -2.826816E-03 | 1.169036E-02 | 9.499892E-03 | -9.451979E-03 | 2.021515E-03 | -6.09657E-05 |
| 8 | -5.344694 | -5.134108E-02 | 3.850426E-03 | 3.805224E-01 | -6.961744E-01 | 7.905856E-01 | -4.800739E-01 | 4.649574E-02 | 6.504979E-02 | 5.732962E-04 | -1.892918E-02 | 5.737339E-03 | 5.04045E-04 | -1.097575E-03 | 4.579034E-04 | -6.638278E-05 |
| 9 | -34.23233 | -9.004415E-03 | -4.461493E-01 | 2.628984E-01 | 1.741196E-01 | -1.836234E-01 | 5.828621E-04 | 4.162313E-02 | -3.27575E-04 | -8.608082E-03 | -8.068099E-04 | 2.154616E-03 | -3.398316E-04 | -1.022323E-04 | 2.802136E-05 | -1.179153E-06 |
| 10 | -5.408815 | 9.05732E-02 | -3.408868E-01 | 1.664896E-01 | 1.035598E-01 | -1.146341E-01 | 1.229769E-02 | 1.867808E-02 | -3.949783E-03 | -8.297714E-03 | 1.596494E-03 | 2.123603E-05 | -2.26644E-04 | 8.884621E-05 | -1.525925E-05 | 1.318262E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- Unclear: off the axis the rays do not meet although the values agree with the text of the patent.
  At least two aspheric terms must be misprinted; it is not settled which. The page image is needed.
