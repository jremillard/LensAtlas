# Miniature camera lens, 6 elements, 3.03 mm, f/2.1

- lens: US12174347B2/table-7
- source: US12174347B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.03
- f_number: 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.03 mm at f/2.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.213 behind surface 1, as printed in the patent.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.53.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3252 | 0.3649 | 1.55 / 56.1 | element 1, asphere |
| 2 | 2.6664 | 0.2901 | air | asphere |
| 3 | -40.2198 | 0.3461 | 1.55 / 56.1 | element 2, asphere |
| 4 | -4.1656 | 0.0409 | air | asphere |
| 5 | -10.2195 | 0.215 | 1.68 / 19.2 | element 3, asphere |
| 6 | -18.6532 | 0.1248 | air | asphere |
| 7 | -183.8960 | 0.215 | 1.67 / 20.4 | element 4, asphere |
| 8 | 5.4727 | 0.2108 | air | asphere |
| 9 | -2.4635 | 0.6863 | 1.55 / 56.1 | element 5, asphere |
| 10 | -0.7910 | 0.1878 | air | asphere |
| 11 | 2.5066 | 0.42 | 1.54 / 55.7 | element 6, asphere |
| 12 | 0.7092 | 0.6786 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.0092 | 5.9026E-02 | 4.8892E+00 | -1.1337E+02 | 1.6512E+03 | -1.6044E+04 | 1.0795E+05 | -5.1446E+05 | 1.7543E+06 | -4.2756E+06 |
| 2 | 7.581 | -2.4261E-02 | -7.9398E-01 | 2.1354E+01 | -3.8128E+02 | 4.3942E+03 | -3.4358E+04 | 1.8744E+05 | -7.2406E+05 | 1.9852E+06 |
| 3 | -0.8102 | -1.2952E-01 | 2.4488E-01 | -3.1238E+00 | 1.6238E+01 | -5.3182E+01 | 8.9818E+01 | -1.4871E+01 | -2.2095E+02 | 3.3862E+02 |
| 4 | 0 | 1.3513E-01 | -3.6309E+00 | 3.5087E-01 | 3.8894E+02 | -5.0422E+03 | 3.5141E+04 | -1.5692E+05 | 4.7326E+05 | -9.7701E+05 |
| 5 | 0 | 3.214E-01 | -3.1924E+00 | -2.2039E+01 | 6.3498E+02 | -6.6168E+03 | 4.1806E+04 | -1.7784E+05 | 5.2997E+05 | -1.1217E+06 |
| 6 | -41.4921 | 5.5426E-01 | -6.3935E+00 | 4.8159E+01 | -2.6431E+02 | 1.0146E+03 | -2.7441E+03 | 5.2532E+03 | -7.0783E+03 | 6.5674E+03 |
| 7 | -99 | 2.4606E-01 | -6.2019E+00 | 4E+01 | -1.6426E+02 | 4.5529E+02 | -8.6646E+02 | 1.1279E+03 | -9.8132E+02 | 5.4316E+02 |
| 8 | 0 | 4.5901E-02 | -2.8998E+00 | 1.1744E+01 | -2.0001E+01 | -2.1893E+01 | 2.1092E+02 | -5.8197E+02 | 9.6372E+02 | -1.07E+03 |
| 9 | 0 | 1.5527E-01 | -9.7459E-01 | 8.3106E-01 | 3.944E+00 | -1.4247E+01 | 2.3253E+01 | -2.2583E+01 | 1.3656E+01 | -4.9568E+00 |
| 10 | -1 | 2.1688E-01 | -2.0341E-01 | -6.0923E-01 | 2.1455E+00 | -2.0921E+00 | -2.3584E+00 | 9.9505E+00 | -1.4711E+01 | 1.2986E+01 |
| 11 | -54.459 | -1.8592E-01 | 2.6451E-02 | 1.9484E-01 | -2.0783E-01 | -8.6299E-03 | 1.916E-01 | -1.9803E-01 | 1.117E-01 | -4.0672E-02 |
| 12 | -4.3871 | -2.2637E-01 | 2.9683E-01 | -3.3354E-01 | 3.0339E-01 | -2.1415E-01 | 1.1374E-01 | -4.4883E-02 | 1.3088E-02 | -2.8003E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0436 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.678 for 1.68 / 19.2 the focal length is 3.026 mm and the rays meet; with
  the printed ones it is 2.993 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The patent prints the aspheric terms only up to A20, although they still grow at that power. The
  faces are right to about 0.35 mm from the axis, half of the aperture; outside of that the printed
  terms give no usable face, and the higher ones are not in the text.
