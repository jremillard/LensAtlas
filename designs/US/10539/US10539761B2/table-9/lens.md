# Miniature camera lens, 6 elements, 3.897 mm, f/2.1

- lens: US10539761B2/table-9
- source: US10539761B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.897
- f_number: 2.1
- half_field_deg: 37.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.897 mm at f/2.1, with a half field of
37.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.03 behind surface 1, as printed in the patent.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 37.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3753 | 0.23 | 1.9537 / 32.32 | element 1, asphere |
| 2 | 1.4781 | 0.03 | air | asphere |
| 3 | 1.5802 | 0.573 | 1.6204 / 60.34 | element 2, asphere |
| 4 | -6.2133 | 0.587 | air | asphere |
| 5 | 26.8595 | 0.247 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 5.7060 | 0.38 | air | asphere |
| 7 | -2.2808 | 0.628 | 1.5449 / 55.93 | element 4, asphere |
| 8 | -1.6961 | 0.03 | air | asphere |
| 9 | 3.7819 | 0.682 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -7.4675 | 0.639 | air | asphere |
| 11 | -1.7887 | 0.23 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 3.9006 | 0.156 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.8958 | -5.2388E-02 | -2.166E-02 | 6.4862E-03 | -1.1522E-01 | 2.3645E-01 | -2.0771E-01 | 7.066E-02 |
| 2 | -6.4652 | -2.7235E-02 | 1.4068E-02 | -2.3451E-01 | 3.8657E-01 | -3.6146E-01 | 1.7175E-01 | -2.7729E-02 |
| 3 | -7.6098 | 9.4808E-02 | 1.7027E-02 | -1.1149E-01 | 1.7483E-01 | -7.837E-02 | -2.135E-02 | 1.9197E-02 |
| 4 | 2.9857 | -2.7807E-02 | 2.2959E-02 | 1.1254E-01 | -2.0149E-01 | 3.1527E-01 | -2.4081E-01 | 5.9563E-02 |
| 5 | -125.44 | -2.2182E-01 | -8.5697E-03 | 6.8966E-02 | -3.2628E-02 | -2.043E-02 | 2.5034E-02 | -1.331E-02 |
| 6 | 15.416 | -1.7432E-01 | 8.4297E-03 | 1.7732E-02 | -1.7536E-03 | -2.2439E-04 | -4.2578E-03 | 2.5819E-03 |
| 7 | 1.7927 | 1.0364E-01 | -6.9196E-02 | 3.0728E-03 | 5.9996E-03 | -1.8217E-03 | -3.2344E-03 | 2.8025E-03 |
| 8 | -3.8847 | -7.5713E-02 | 1.5117E-02 | -6.6948E-03 | -1.5958E-03 | -2.2853E-04 | 5.5464E-05 | 9.7314E-05 |
| 9 | 1.207 | -5.2202E-02 | 6.8074E-03 | -3.5213E-03 | -5.9059E-04 | 2.0029E-04 | 6.2522E-05 | -1.8628E-05 |
| 10 | 14.194 | -1.8497E-03 | -1.3246E-02 | 4.393E-04 | 3.1173E-04 | 4.5565E-05 | 1.8513E-06 | 4.1719E-06 |
| 11 | -0.50366 | -3.7307E-02 | 7.4793E-03 | 1.243E-03 | 2.252E-06 | -3.6185E-07 | -2.5512E-07 | -1.3199E-06 |
| 12 | -22.49 | -4.7058E-02 | 1.3463E-02 | -1.5534E-03 | -3.475E-05 | 1.0445E-05 | 1.1224E-06 | -1.6385E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.897 | mm | 0.0156 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.84 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
