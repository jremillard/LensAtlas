# Miniature camera lens, 5 elements, 5.08 mm, f/2.03

- lens: US12044826B2/table-4
- source: US12044826B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 2.03
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly having specified relationship of focal length to field of view". It has 5 elements and 10
aspheric surfaces. The focal length is 5.08 mm at f/2.03, with a half field of 41.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4072 behind surface 1, as printed in the patent.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9703 | 0.6823 | 1.55 / 56.1 | element 1, asphere |
| 2 | 8.6229 | 0.1736 | air | asphere |
| 3 | 10.8217 | 0.2605 | 1.67 / 19.2 | element 2, asphere |
| 4 | 4.0504 | 0.4823 | air | asphere |
| 5 | -17.4661 | 0.68 | 1.57 / 38.0 | element 3, asphere |
| 6 | -6.8900 | 0.7382 | air | asphere |
| 7 | 6.3876 | 0.6728 | 1.55 / 56.1 | element 4, asphere |
| 8 | -50.0000 | 0.7697 | air | asphere |
| 9 | 4.5797 | 0.5992 | 1.54 / 55.9 | element 5, asphere |
| 10 | 1.5844 | 0.415 | air | asphere |
| 11 | infinity | 0.2963 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3701 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 4.0314E-03 | 4.9948E-03 | -7.2441E-03 | 6.3534E-03 | 1.7771E-03 | -8.6313E-03 | 6.949E-03 | -2.316E-03 | 2.4551E-04 |
| 2 | 10.703 | -3.3198E-02 | 2.4065E-02 | -4.0168E-02 | 1.1761E-01 | -2.4163E-01 | 3.0093E-01 | -2.2232E-01 | 8.9694E-02 | -1.5266E-02 |
| 3 | 61.07 | -6.3433E-02 | 6.4056E-02 | -2.6179E-02 | 2.8603E-02 | -8.3577E-02 | 1.2647E-01 | -1.0233E-01 | 4.3724E-02 | -7.9149E-03 |
| 4 | 8.2349 | -4.3058E-02 | 7.0605E-02 | -1.056E-01 | 3.3829E-01 | -7.7148E-01 | 1.0624E+00 | -8.6391E-01 | 3.8528E-01 | -7.2706E-02 |
| 5 | -98.3446 | -5.7711E-02 | -5.5868E-04 | -8.4834E-03 | 4.8575E-02 | -1.3248E-01 | 1.7869E-01 | -1.2867E-01 | 4.6914E-02 | -6.2578E-03 |
| 6 | 7.7142 | -4.8875E-02 | -1.7561E-02 | 5.8957E-02 | -1.1885E-01 | 1.4475E-01 | -1.0945E-01 | 5.0163E-02 | -1.2773E-02 | 1.3974E-03 |
| 7 | -37.5509 | 7.2775E-03 | -1.9088E-02 | 1.2562E-02 | -8.488E-03 | 3.6905E-03 | -1.008E-03 | 1.7011E-04 | -1.5899E-05 | 6.2023E-07 |
| 8 | 99 | -6.4473E-04 | 7.3197E-04 | -5.4834E-04 | -6.2016E-04 | 4.0596E-04 | -9.8624E-05 | 1.2274E-05 | -7.8911E-07 | 2.0945E-08 |
| 9 | -49.2259 | -1.1327E-01 | 2.4988E-02 | -1.0622E-03 | -4.3049E-04 | 9.6034E-05 | -1.0016E-05 | 6.0569E-07 | -2.0491E-08 | 3.0106E-10 |
| 10 | -5.7775 | -5.4497E-02 | 1.6098E-02 | -3.6196E-03 | 5.7163E-04 | -5.907E-05 | 3.6335E-06 | -1.1321E-07 | 9.9332E-10 | 1.5761E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.567 for 1.57 / 38.0 the focal length is 5.083 mm and the rays meet; with
  the printed ones it is 4.975 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
