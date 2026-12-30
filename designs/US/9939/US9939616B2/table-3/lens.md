# Miniature camera lens, 6 elements, 4.3 mm, f/2.2

- lens: US9939616B2/table-3
- source: US9939616B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.2
- half_field_deg: 40.5355
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KOLEN CO., LTD. from the patent "Wide angle lens system and imaging
device having the same". It has 6 elements and 12 aspheric surfaces. The focal length is 4.3 mm at
f/2.2, with a half field of 40.5355 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 40.5355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7727 | 0.4494 | 1.546 / 56.093 | element 1, asphere |
| 2 | 2.4448 | 0.0489 | air | asphere |
| 3 | 3.3097 | 0.4598 | 1.546 / 56.093 | element 2, asphere |
| 4 | -12.0902 | 0.03 | air | asphere |
| 5 | 6.8698 | 0.24 | 1.656 / 21.465 | element 3, asphere |
| 6 | 2.8808 | 0.4505 | air | asphere |
| 7 | -50.2925 | 0.3202 | 1.656 / 21.465 | element 4, asphere |
| 8 | -28.6158 | 0.3697 | air | asphere |
| 9 | 10.5233 | 0.6031 | 1.546 / 56.093 | element 5, asphere |
| 10 | 6.9911 | 0.2251 | air | asphere |
| 11 | 1.5591 | 0.7233 | 1.546 / 56.093 | element 6, asphere |
| 12 | 1.3219 | 0.32 | air | asphere |
| 13 | infinity | 0.21 | air |  |
| 14 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.612 | -8.1E-03 | -9.9E-03 | 7.3E-03 | -9.5E-02 | 2.674E-01 | -3.954E-01 | 2.336E-01 | 1.51E-02 | -4.6E-02 |
| 2 | -4.1625 | -3.91E-02 | -2.367E-01 | 9.589E-01 | -4.0309E+00 | 1.01767E+01 | -1.52267E+01 | 1.4088E+01 | -7.3681E+00 | 1.5993E+00 |
| 3 | -9.8056 | -2.52E-02 | -2.033E-01 | 6.674E-01 | -2.0562E+00 | 3.3684E+00 | -1.5036E+00 | -1.8329E+00 | 2.4573E+00 | -9.049E-01 |
| 4 | 0 | 9E-04 | -2.438E-01 | 1.1521E+00 | -3.978E+00 | 9.4522E+00 | -1.44691E+01 | 1.34578E+01 | -6.8702E+00 | 1.4571E+00 |
| 5 | 45.1543 | -3.1E-02 | -2.286E-01 | 8.932E-01 | -2.4757E+00 | 4.1254E+00 | -3.7518E+00 | 1.0546E+00 | 8.811E-01 | -5.756E-01 |
| 6 | -10.4026 | 4.05E-02 | -8.03E-02 | 3.016E-01 | -8.203E-01 | 1.4776E+00 | -1.7427E+00 | 1.3258E+00 | -5.803E-01 | 1.109E-01 |
| 7 | 0 | -2.4E-02 | -6.37E-02 | -5.54E-02 | 6.188E-01 | -1.3521E+00 | 1.5671E+00 | -1.0601E+00 | 3.947E-01 | -6.31E-02 |
| 8 | 0 | 1.52E-02 | -1.666E-01 | 1.601E-01 | 1.2E-02 | -1.505E-01 | 1.52E-01 | -7.6E-02 | 1.94E-02 | -2E-03 |
| 9 | 0 | 1.283E-01 | -1.667E-01 | 9.61E-02 | -4.6E-02 | 1.44E-02 | 1E-04 | -2.1E-03 | 7E-04 | -7.1717E-05 |
| 10 | 0 | -8.45E-02 | 2.435E-01 | -2.985E-01 | 2.003E-01 | -8.52E-02 | 2.35E-02 | -4.1E-03 | 4E-04 | -1.7995E-05 |
| 11 | -6.9269 | -1.468E-01 | 7.15E-02 | -1.37E-02 | -8.3E-03 | 5.7E-03 | -1.4E-03 | 2E-04 | -1.265E-05 | 3.46E-07 |
| 12 | -3.7167 | -1.082E-01 | 5.09E-02 | -1.76E-02 | 3.8E-03 | -5E-04 | 5.9583E-05 | -5.4885E-06 | 3.4093E-07 | -9.5697E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0172 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 10 prints ImgH 7.494 or 7.486. That is the whole diagonal: the half is 3.75.
