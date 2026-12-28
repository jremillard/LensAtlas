# Miniature camera lens, 6 elements, 4.272 mm, f/2.18

- lens: US10935757B2/embodiment-3
- source: US10935757B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.272
- f_number: 2.18
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.272 mm at f/2.18, with a half field
of 42.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.22 | air | stop in the patent, stop |
| 2 | 1.937 | 0.547 | 1.545 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 47.297 | 0.035 | air | 2 in the patent, asphere |
| 4 | 5.92 | 0.253 | 1.671 / 19.243 | 3 in the patent, element 2, asphere |
| 5 | 3.097 | 0.341 | air | 4 in the patent, asphere |
| 6 | -7.534 | 0.23 | 1.859 / 22.729 | 5 in the patent, element 3, asphere |
| 7 | -21.768 | 0.107 | air | 6 in the patent, asphere |
| 8 | 8.109 | 0.489 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | 19.574 | 0.53 | air | 8 in the patent, asphere |
| 10 | 49.717 | 0.543 | 1.773 / 49.624 | 9 in the patent, element 5, asphere |
| 11 | -2.996 | 1.036 | air | 10 in the patent, asphere |
| 12 | -1.766 | 0.26 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 7.56 | 0.122 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.057623 | -4.3507E-03 | -3.9941E-04 | -2.8563E-02 | 1.665E-02 | 3.127E-04 | -1.1284E-02 | 0 |
| 3 | 0 | -3.3938E-04 | -3.4213E-02 | -2.8613E-04 | -3.2946E-03 | 9.1516E-04 | 4.6439E-04 | -3.7377E-03 |
| 4 | 7.5554 | -4.3906E-03 | -1.6725E-02 | 1.178E-02 | 4.2633E-03 | 1.0977E-04 | -9.7045E-04 | -8.4021E-04 |
| 5 | 1.4005 | -1.1983E-02 | -1.005E-02 | 3.4346E-03 | 3.4449E-03 | -8.5152E-05 | -7.8948E-04 | -1.7945E-03 |
| 6 | -20.601 | -1.2368E-02 | -2.3352E-02 | 6.3715E-04 | 1.3581E-03 | -1.2729E-04 | 1.3259E-03 | 1.4871E-03 |
| 7 | 180 | -1.7235E-02 | 2.2104E-02 | 3.8852E-03 | 2.9762E-04 | 5.654E-04 | 2.4071E-04 | 4.2782E-04 |
| 8 | -150 | -1.0233E-01 | 4.5143E-02 | -1.9705E-03 | -1.5888E-03 | 1.1653E-03 | -4.3703E-06 | -3.0941E-04 |
| 9 | -200 | -1.071E-01 | 1.6906E-02 | -8.7079E-03 | 3.5799E-03 | -5.7808E-04 | 7.5087E-06 | 1.3094E-04 |
| 10 | 0 | -1.0101E-02 | -1.3445E-03 | -1.754E-03 | 3.2498E-04 | -2.2291E-05 | 1.5008E-06 | 5.9948E-07 |
| 11 | -0.28762 | 2.524E-02 | 2.1627E-03 | -1.5991E-03 | 1.7373E-04 | 2.2324E-05 | -5.4097E-06 | 2.0427E-07 |
| 12 | -3.5532 | -3.5266E-02 | 6.3378E-03 | 3.5651E-04 | -1.0152E-04 | -2.1479E-06 | 9.7908E-07 | -3.5107E-08 |
| 13 | 4.6981 | -3.0443E-02 | 3.4356E-03 | -2.8782E-04 | 1.1503E-06 | 1.2957E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.272 | mm | 0.0171 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
