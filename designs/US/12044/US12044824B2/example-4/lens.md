# Camera lens, 4 elements, 12.6 mm, f/3.4

- lens: US12044824B2/example-4
- source: US12044824B2
- example: Example 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.6
- f_number: 3.4
- half_field_deg: 12.195
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by an unnamed owner from the patent "Optical lens assembly and photographing module".
It has 4 elements and 8 aspheric surfaces. The focal length is 12.6 mm at f/3.4, with a half field
of 12.195 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.4 (focal length divided by entrance pupil diameter).
- Half field: 12.195 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.838 | 2.385 | 1.54 / 56 | element 1, asphere |
| 2 | -48.196 | 0.079 | air | asphere |
| 3 | infinity | 0.176 | air | stop |
| 4 | 19.062 | 2.457 | 1.66 / 20.37 | element 2, asphere |
| 5 | 7.928 | 0.686 | air | asphere |
| 6 | 69.251 | 1.429 | 1.54 / 56 | element 3, asphere |
| 7 | 5.649 | 0.204 | air | asphere |
| 8 | 43.075 | 1.317 | 1.66 / 20.37 | element 4, asphere |
| 9 | -33.004 | 0.535 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 11 | infinity | 3.557 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.0856 | -6.4559E-04 | -2.5217E-04 | -7.8863E-06 | -2.2301E-06 | 3.5666E-08 | 0 | 0 |
| 2 | 199.84 | -9.0343E-03 | 2.8475E-03 | -6.2927E-04 | 5.9922E-05 | -3.579E-06 | 0 | 0 |
| 4 | 93.141 | -2.613E-03 | 3.3291E-03 | -7.5582E-04 | 3.8116E-05 | 0 | 0 | 0 |
| 5 | -24.096 | 1.1847E-02 | 4.138E-03 | -9.8853E-04 | 2.6641E-04 | -3.5522E-05 | -4.4392E-06 | 0 |
| 6 | -190.37 | -1.9507E-02 | 4.7807E-03 | -1.8983E-03 | 9.2454E-05 | 4.3546E-06 | 3.2086E-06 | -5.104E-06 |
| 7 | -3.9821 | -1.5152E-02 | 9.54E-03 | -5.4469E-03 | 1.4096E-03 | -1.921E-04 | 7.3593E-06 | 1.6056E-06 |
| 8 | -134.65 | -2.8367E-03 | 6.0277E-03 | -3.0027E-03 | 7.0886E-04 | -8.5577E-05 | 7.2358E-06 | -9.2174E-09 |
| 9 | 200 | 9.0766E-05 | 3.7026E-04 | -1.4445E-05 | -6.4115E-06 | 1.6545E-05 | -4.4125E-06 | 4.8053E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.6 | mm | 0.272 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.20, 1.544 for 1.54 / 56,
  1.661 for 1.66 / 20.37 the focal length is 12.66 mm and the rays meet; with the printed ones it is
  12.81 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
