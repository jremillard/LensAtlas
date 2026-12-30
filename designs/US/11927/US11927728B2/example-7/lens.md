# Miniature camera lens, 10 elements, 7.46 mm, f/1.6

- lens: US11927728B2/example-7
- source: US11927728B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.46
- f_number: 1.6
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.46 mm at f/1.6, with a half field of
38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.7657 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4026 | 0.9302 | 1.55 / 56.1 | element 1, asphere |
| 2 | 15 | 0.1549 | air | asphere |
| 3 | 32.66 | 0.32 | 1.67 / 20.4 | element 2, asphere |
| 4 | 18.8417 | 0.05 | air | asphere |
| 5 | 30.2983 | 0.32 | 1.67 / 20.4 | element 3, asphere |
| 6 | 8.1283 | 0.1627 | air | asphere |
| 7 | 4.184 | 0.8672 | 1.55 / 56.1 | element 4, asphere |
| 8 | 12.0832 | 0.3826 | air | asphere |
| 9 | 7.1923 | 0.32 | 1.67 / 20.4 | element 5, asphere |
| 10 | 7.9188 | 0.5634 | air | asphere |
| 11 | -5.9549 | 0.4356 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.3024 | 0.05 | air | asphere |
| 13 | -23.0095 | 0.6647 | 1.68 / 19.2 | element 7, asphere |
| 14 | -19.5642 | 0.3945 | air | asphere |
| 15 | -21.6292 | 0.7388 | 1.67 / 20.4 | element 8, asphere |
| 16 | -20.3679 | 0.6089 | air | asphere |
| 17 | -6.1273 | 0.45 | 1.62 / 23.5 | element 9, asphere |
| 18 | -7.9804 | 0.2072 | air | asphere |
| 19 | -4.1631 | 0.45 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.3485 | 0.2367 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | plate |
| 22 | infinity | 0.3827 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2737 | -2.5792E-04 | 1.422E-04 | -6.3967E-04 | 3.6227E-04 | -1.2677E-04 | 2.2308E-05 | -1.2925E-06 | -1.2536E-07 | 1.5937E-08 |
| 2 | -59.7521 | 9.0095E-03 | -1.1105E-02 | 7.6397E-03 | -3.6781E-03 | 1.1912E-03 | -2.5521E-04 | 3.4872E-05 | -2.7808E-06 | 1.0145E-07 |
| 3 | -99 | 1.65E-03 | -1.8504E-02 | 2.0607E-02 | -1.193E-02 | 4.319E-03 | -1.0184E-03 | 1.5102E-04 | -1.2672E-05 | 4.5523E-07 |
| 4 | 63.3035 | 1.0657E-02 | -4.5558E-02 | 5.4991E-02 | -3.4862E-02 | 1.3468E-02 | -3.2744E-03 | 4.8897E-04 | -4.0888E-05 | 1.4554E-06 |
| 5 | 99 | 2.9511E-02 | -4.6734E-02 | 4.4217E-02 | -2.5959E-02 | 9.5663E-03 | -2.1505E-03 | 2.8229E-04 | -1.9396E-05 | 5.0213E-07 |
| 6 | -47.7772 | 1.613E-02 | -1.6583E-02 | 6.1898E-03 | -6.6818E-04 | -3.6919E-04 | 2.503E-04 | -6.7597E-05 | 8.4422E-06 | -4.0271E-07 |
| 7 | 0.2953 | -1.3531E-02 | 9.0331E-04 | -2.8262E-03 | 3.5392E-03 | -1.9947E-03 | 7.1166E-04 | -1.5766E-04 | 1.9478E-05 | -1.0259E-06 |
| 8 | 29.642 | -1.5851E-02 | -1.6834E-03 | 1.494E-03 | -1.8536E-03 | 1.536E-03 | -6.6272E-04 | 1.5895E-04 | -1.9924E-05 | 9.8306E-07 |
| 9 | -10.4495 | -1.7742E-02 | -6.4186E-03 | 4.4554E-03 | -5.2788E-03 | 4.7281E-03 | -2.1258E-03 | 5.148E-04 | -6.5343E-05 | 3.3905E-06 |
| 10 | -55.59 | 5.6919E-03 | -1.4418E-02 | 1.3289E-02 | -1.2514E-02 | 8.6695E-03 | -3.5527E-03 | 8.4326E-04 | -1.0812E-04 | 5.8001E-06 |
| 11 | -1.7691 | 3.5072E-03 | 1.268E-04 | 1.127E-02 | -1.5111E-02 | 9.3489E-03 | -3.2565E-03 | 6.4827E-04 | -6.8416E-05 | 2.9464E-06 |
| 12 | 0.4206 | -9.4198E-03 | 3.4388E-02 | -2.3543E-02 | 7.1597E-03 | -1.4298E-04 | -5.0545E-04 | 1.3307E-04 | -1.3245E-05 | 4.2142E-07 |
| 13 | 93.4181 | -2.0536E-02 | 2.5265E-02 | -2.5908E-02 | 1.4437E-02 | -5.3175E-03 | 1.4235E-03 | -2.6869E-04 | 3.0852E-05 | -1.5621E-06 |
| 14 | 53.1133 | -7.9582E-03 | -4.3819E-03 | -2.5551E-04 | 5.3817E-04 | -2.0496E-04 | 7.1572E-05 | -1.7804E-05 | 2.2773E-06 | -1.1079E-07 |
| 15 | -99 | -4.7922E-03 | -7.8927E-03 | 2.738E-03 | -1.6634E-03 | 7.6688E-04 | -1.9137E-04 | 2.5193E-05 | -1.6282E-06 | 3.9824E-08 |
| 16 | 29.4781 | 5.707E-03 | -4.5719E-03 | 4.3815E-04 | 2.4964E-04 | -9.2729E-05 | 1.3794E-05 | -1.0539E-06 | 4.0775E-08 | -6.3344E-10 |
| 17 | 0.4873 | 1.6506E-02 | -1.3307E-02 | 3.2255E-03 | -1.4354E-04 | -8.1321E-05 | 1.7369E-05 | -1.5267E-06 | 6.4518E-08 | -1.0794E-09 |
| 18 | 1.4294 | 2.941E-02 | -1.6986E-02 | 4.3884E-03 | -6.404E-04 | 5.2328E-05 | -1.9867E-06 | -7.9594E-09 | 3.0889E-09 | -7.0044E-11 |
| 19 | -2.1705 | 1.8374E-02 | -7.3895E-03 | 1.6412E-03 | -2.1399E-04 | 1.7686E-05 | -9.387E-07 | 3.0953E-08 | -5.761E-10 | 4.6159E-12 |
| 20 | 11.5992 | -7.7371E-03 | 9.6007E-04 | -1.0332E-04 | 7.3643E-06 | -3.2962E-07 | 1.1355E-08 | -3.6947E-10 | 8.8266E-12 | -9.3452E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.46 | mm | 0.15 | printed | table of Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 7.33 mm and the patent prints 7.46. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding (1.517, 1.546,
  1.620, 1.666, 1.678), taken from the printed focal lengths of the single lenses, it is 7.427 mm.
- Real rays at 60 % of the aperture meet within 7.8 micrometers up to 85 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The table was read by an AI from the text of the patent and traced before it was taken.
