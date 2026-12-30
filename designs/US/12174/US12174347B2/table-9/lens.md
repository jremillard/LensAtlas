# Miniature camera lens, 6 elements, 3.05 mm, f/1.94

- lens: US12174347B2/table-9
- source: US12174347B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.05
- f_number: 1.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.05 mm at f/1.94.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.2519 behind surface 1, as printed in the patent.
- F-number 1.94 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.53.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3552 | 0.4009 | 1.55 / 56.1 | element 1, asphere |
| 2 | 2.8463 | 0.29 | air | asphere |
| 3 | -49.0514 | 0.3544 | 1.55 / 56.1 | element 2, asphere |
| 4 | -4.1419 | 0.04 | air | asphere |
| 5 | -7.5934 | 0.215 | 1.68 / 19.2 | element 3, asphere |
| 6 | -13.2928 | 0.1214 | air | asphere |
| 7 | -33.2716 | 0.215 | 1.67 / 20.4 | element 4, asphere |
| 8 | 5.5893 | 0.189 | air | asphere |
| 9 | -3.0061 | 0.7206 | 1.55 / 56.1 | element 5, asphere |
| 10 | -0.7876 | 0.1825 | air | asphere |
| 11 | 3.1914 | 0.42 | 1.54 / 55.7 | element 6, asphere |
| 12 | 0.7334 | 0.6751 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3162 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.0342 | 4.8404E-02 | 4.1826E+00 | -8.5487E+01 | 1.1177E+03 | -9.8788E+03 | 6.1114E+04 | -2.7041E+05 | 8.6511E+05 | -2.0029E+06 |
| 2 | 8.4426 | -2.4936E-02 | -3.8792E-01 | 7.9726E+00 | -1.1615E+02 | 1.0358E+03 | -5.7641E+03 | 1.8988E+04 | -2.638E+04 | -5.4495E+04 |
| 3 | -96.0611 | -1.57E-01 | 1.5646E+00 | -2.5326E+01 | 2.4521E+02 | -1.5624E+03 | 6.6869E+03 | -1.9339E+04 | 3.7264E+04 | -4.5824E+04 |
| 4 | 0 | 1.8795E-01 | -2.3564E+00 | -3.2224E+01 | 7.3452E+02 | -7.1561E+03 | 4.3131E+04 | -1.7479E+05 | 4.8999E+05 | -9.5347E+05 |
| 5 | 0 | 4.1179E-01 | -4.1497E+00 | 1.3602E+00 | 1.6593E+02 | -1.2512E+03 | 3.3982E+03 | 6.9921E+03 | -9.0848E+04 | 3.5561E+05 |
| 6 | -89.7515 | 5.0177E-01 | -4.7714E+00 | 3.0266E+01 | -1.5511E+02 | 5.8871E+02 | -1.6143E+03 | 3.1623E+03 | -4.374E+03 | 4.1676E+03 |
| 7 | -13.2154 | 2.8405E-02 | -2.9578E+00 | 1.5795E+01 | -4.9871E+01 | 8.3966E+01 | -8.0753E+00 | -2.997E+02 | 7.0922E+02 | -8.4094E+02 |
| 8 | 0 | -1.7075E-01 | -1.0033E+00 | 2.154E+00 | 1.2071E+01 | -9.8651E+01 | 3.4945E+02 | -7.7664E+02 | 1.1797E+03 | -1.2585E+03 |
| 9 | 0 | 4.6601E-02 | -7.2915E-01 | 1.3176E+00 | -4.3462E-01 | -2.3778E+00 | 5.1E+00 | -4.9945E+00 | 2.5668E+00 | -5.0583E-01 |
| 10 | -1 | 2.6662E-01 | -4.0582E-01 | -2.5744E-01 | 2.9768E+00 | -7.4973E+00 | 1.0459E+01 | -8.4313E+00 | 2.9737E+00 | 1.1978E+00 |
| 11 | -63.7171 | -2.1179E-01 | 3.9163E-02 | 3.4886E-01 | -6.4676E-01 | 5.9379E-01 | -3.2684E-01 | 1.0721E-01 | -1.5837E-02 | -2.3856E-03 |
| 12 | -4.305 | -2.5093E-01 | 3.4471E-01 | -3.7499E-01 | 3.1356E-01 | -1.9964E-01 | 9.5507E-02 | -3.4083E-02 | 9.033E-03 | -1.7654E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0448 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.678 for 1.68 / 19.2 the focal length is 3.046 mm and the rays meet; with
  the printed ones it is 3.012 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The patent prints the aspheric terms only up to A20, although they still grow at that power. The
  faces are right to about 0.35 mm from the axis, half of the aperture; outside of that the printed
  terms give no usable face, and the higher ones are not in the text.
