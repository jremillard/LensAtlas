# Telephoto lens, 4 elements, 11.78 mm, f/3.43

- lens: US12044824B2/example-3
- source: US12044824B2
- example: Example 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.78
- f_number: 3.43
- half_field_deg: 9.75
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 4 elements and 8 aspheric surfaces. The focal length is 11.78 mm at f/3.43, with a
half field of 9.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.43 (focal length divided by entrance pupil diameter).
- Half field: 9.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.823 | 1.5 | 1.54 / 56 | element 1, asphere |
| 2 | 20.386 | 0.08 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 11.613 | 1.257 | 1.66 / 20.37 | element 2, asphere |
| 5 | 3.479 | 0.754 | air | asphere |
| 6 | 18.425 | 1.5 | 1.54 / 56 | element 3, asphere |
| 7 | 7.043 | 0.5 | air | asphere |
| 8 | -5.784 | 1 | 1.66 / 20.37 | element 4, asphere |
| 9 | -4.956 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 11 | infinity | 4.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.41194 | 8.5378E-04 | 5.3241E-04 | -1.2997E-04 | 3.2907E-05 | -4.7294E-06 | 0 | 0 |
| 2 | 0 | -9.7009E-03 | 1.0187E-02 | -3.5919E-03 | 3.9463E-04 | 5.2154E-06 | 0 | 0 |
| 4 | 25.771 | -9.9792E-03 | 1.1148E-02 | -4.2863E-03 | 5.3726E-04 | 0 | 0 | 0 |
| 5 | -1.3726 | 9.9348E-03 | 1.1796E-02 | -5.3868E-03 | 3.8426E-03 | -1.8446E-03 | 4.9829E-04 | 0 |
| 6 | 0 | -7.0163E-03 | 3.1252E-03 | 2.039E-03 | -2.7627E-04 | -1.624E-03 | 1.1132E-03 | -1.8881E-04 |
| 7 | 0 | -1.9856E-02 | 1.2375E-02 | -1.4398E-02 | 1.1565E-02 | -5.5251E-03 | 1.0021E-03 | -3.0639E-05 |
| 8 | 0 | -3.3768E-02 | 3.7411E-03 | -8.3322E-03 | 5.1671E-03 | -1.8024E-03 | -7.0609E-05 | 3.8532E-05 |
| 9 | 6.1153 | -9.1693E-03 | 1.5702E-03 | -6.5417E-04 | 1.9566E-04 | 1.2791E-04 | -8.8406E-05 | 1.7583E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.78 | mm | 0.23 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.20, 1.544 for 1.54 / 56
  the focal length is 11.79 mm and the rays meet; with the printed ones it is 11.99 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
