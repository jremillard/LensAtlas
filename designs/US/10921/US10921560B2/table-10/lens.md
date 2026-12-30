# Wide-angle lens, 5 elements, 2.87 mm

- lens: US10921560B2/table-10
- source: US10921560B2
- example: Table 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.87 mm, with a half
field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1501 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4074 | 0.3848 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.4189 | 0.3474 | air | asphere |
| 3 | -6.3527 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 11.3167 | 0.03 | air | asphere |
| 5 | 10.5920 | 0.71178 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.6597 | 0.1614 | air | asphere |
| 7 | -4.5714 | 0.4785 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.9510 | 0.4031 | air | asphere |
| 9 | -1.8132 | 0.3291 | 1.55 / 56.1 | element 5, asphere |
| 10 | 1.4593 | 0.3857 | air | asphere |
| 11 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.519 | -6.5026E-02 | 1.3504E+00 | -1.4003E+01 | 8.7648E+01 | -3.4254E+02 | 8.4227E+02 | -1.2667E+03 | 1.0644E+03 | -3.8361E+02 |
| 2 | -61.4684 | 2.0552E-01 | -3.8805E-01 | -1.6046E+00 | 2.5674E+01 | -1.5232E+02 | 4.9682E+02 | -9.3619E+02 | 9.5031E+02 | -4.0422E+02 |
| 3 | 40.9338 | -1.9953E-01 | -3.5357E-01 | 1.0058E+00 | 6.0384E+00 | -7.4877E+01 | 3.0282E+02 | -6.3377E+02 | 6.8569E+02 | -3.0809E+02 |
| 4 | -68.5531 | 6.2592E-02 | -2.3416E+00 | 1.1447E+01 | -3.1261E+01 | 5.0602E+01 | -4.5223E+01 | 1.6551E+01 | 2.9945E+00 | -2.9041E+00 |
| 5 | 34.4387 | 2.1163E-01 | -2.8454E+00 | 1.2861E+01 | -3.4733E+01 | 5.9786E+01 | -6.5301E+01 | 4.3754E+01 | -1.6409E+01 | 2.6394E+00 |
| 6 | 0.8097 | 6.8961E-02 | -5.1854E-01 | -3.0846E-02 | 1.5295E+00 | -2.2853E+00 | 1.4115E+00 | -3.1745E-01 | 0 | 0 |
| 7 | 9.4303 | 1.8042E-01 | -2.6511E-01 | -1.2392E+00 | 3.7514E+00 | -4.5304E+00 | 3.0407E+00 | -1.1892E+00 | 2.5189E-01 | -2.1987E-02 |
| 8 | -3.6628 | 1.3044E-02 | 7.6387E-02 | -6.5353E-01 | 1.2143E+00 | -9.8358E-01 | 4.2097E-01 | -9.864E-02 | 1.1734E-02 | -5.2997E-04 |
| 9 | -0.0722 | 2.452E-01 | -9.3274E-01 | 1.6726E+00 | -1.7488E+00 | 1.1306E+00 | -4.5208E-01 | 1.0899E-01 | -1.4568E-02 | 8.3289E-04 |
| 10 | -2.4924 | -2.7573E-01 | 2.3908E-01 | -1.4593E-01 | 6.2035E-02 | -1.8739E-02 | 3.9817E-03 | -5.6508E-04 | 4.7647E-05 | -1.7854E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0452 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.867 mm and the rays meet; with the printed ones it is
  2.832 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
