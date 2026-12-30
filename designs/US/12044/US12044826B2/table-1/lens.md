# Miniature camera lens, 5 elements, 5.04 mm, f/2.02

- lens: US12044826B2/table-1
- source: US12044826B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.04
- f_number: 2.02
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly having specified relationship of focal length to field of view". It has 5 elements and 10
aspheric surfaces. The focal length is 5.04 mm at f/2.02, with a half field of 42.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3784 behind surface 1, as printed in the patent.
- F-number 2.02 (focal length divided by entrance pupil diameter).
- Half field: 42.2 degrees.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0348 | 0.6638 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.8057 | 0.1729 | air | asphere |
| 3 | 13.4651 | 0.2785 | 1.67 / 19.2 | element 2, asphere |
| 4 | 4.2040 | 0.4639 | air | asphere |
| 5 | -19.9749 | 0.5957 | 1.57 / 38.0 | element 3, asphere |
| 6 | -6.3365 | 0.9818 | air | asphere |
| 7 | 21.1756 | 0.7337 | 1.55 / 56.1 | element 4, asphere |
| 8 | -3.9556 | 0.8252 | air | asphere |
| 9 | -77.5278 | 0.4 | 1.54 / 55.9 | element 5, asphere |
| 10 | 1.9000 | 0.3865 | air | asphere |
| 11 | infinity | 0.2963 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.264901 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1992 | 4.3347E-03 | 1.0409E-03 | 9.0835E-03 | -3.4351E-02 | 6.4565E-02 | -6.8834E-02 | 4.1847E-02 | -1.3504E-02 | 1.7706E-03 |
| 2 | 17.3022 | -2.9093E-02 | 2.332E-02 | -4.1072E-02 | 1.1577E-01 | -2.343E-01 | 2.9251E-01 | -2.1864E-01 | 8.9755E-02 | -1.5587E-02 |
| 3 | 83.5117 | -5.2178E-02 | 5.4735E-02 | -1.2462E-02 | -2.0855E-02 | 2.1196E-02 | 2.3345E-03 | -1.7158E-02 | 1.2069E-02 | -2.9433E-03 |
| 4 | 8.1278 | -3.5729E-02 | 5.1931E-02 | -3.4797E-02 | 7.3969E-02 | -1.8357E-01 | 2.7E-01 | -2.249E-01 | 1.0096E-01 | -1.887E-02 |
| 5 | 13.4232 | -5.4262E-02 | -6.9274E-03 | 1.0003E-02 | -3.3697E-02 | 6.0402E-02 | -8.6183E-02 | 8.3171E-02 | -4.5932E-02 | 1.1079E-02 |
| 6 | 4.9735 | -4.0435E-02 | -2.1076E-02 | 5.3382E-02 | -1.0773E-01 | 1.3499E-01 | -1.0796E-01 | 5.3296E-02 | -1.4843E-02 | 1.7981E-03 |
| 7 | -77.5556 | -3.4338E-03 | -1.3222E-02 | 5.9929E-03 | -3.5083E-03 | 1.7825E-03 | -6.5233E-04 | 1.4734E-04 | -1.7436E-05 | 8.2029E-07 |
| 8 | -1.0224 | 2.032E-02 | -1.8773E-02 | 8.7918E-03 | -3.1953E-03 | 9.8307E-04 | -2.1436E-04 | 2.895E-05 | -2.1455E-06 | 6.6591E-08 |
| 9 | -99 | -1.307E-01 | 3.5947E-02 | -2.4484E-03 | -5.7466E-04 | 1.4968E-04 | -1.5705E-05 | 8.9021E-07 | -2.6745E-08 | 3.3407E-10 |
| 10 | -6.565 | -6.0532E-02 | 1.8811E-02 | -3.7484E-03 | 5.2813E-04 | -5.3803E-05 | 3.8446E-06 | -1.8187E-07 | 5.1012E-09 | -6.3914E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.04 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.3417 for the last distance. There the rays do not meet: they come together
  0.2649 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.567 for 1.57 / 38.0, 1.671 for 1.67 / 19.2 the focal length is 5.036 mm
  and the rays meet; with the printed ones it is 4.934 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
