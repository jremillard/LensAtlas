# Camera lens, 5 elements, 3.294 mm, f/2.41

- lens: US11714262B2/embodiment-4
- source: US11714262B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.294
- f_number: 2.41
- half_field_deg: 40.785
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.294 mm at f/2.41, with a half field of
40.785 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.055 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.785 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.136 | 1.453 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 19.709 | 0.145 | air | asphere |
| 3 | 1.951 | 0.2 | 1.67 / 19.39 | element 2, asphere |
| 4 | 1.853 | 0.277 | air | asphere |
| 5 | -2.18 | 0.2 | 1.67 / 19.39 | element 3, asphere |
| 6 | -3.115 | 0.03 | air | asphere |
| 7 | 3.482 | 0.488 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -1.952 | 0.379 | air | asphere |
| 9 | 4.324 | 0.315 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 0.858 | 0.364 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.247 | 9.7552E-02 | 6.2937E-01 | -9.6447E+00 | 7.4553E+01 | -3.5823E+02 | 1.0848E+03 | -2.0091E+03 |
| 2 | 473.61 | -6.417E-01 | 3.6662E+00 | -2.2413E+01 | 9.2395E+01 | -2.5516E+02 | 4.6583E+02 | -5.3552E+02 |
| 3 | -99 | -1.2014E-01 | -9.9078E-01 | 2.9379E+00 | -5.1927E+00 | 1.7152E-01 | 2.4599E+01 | -5.0459E+01 |
| 4 | -98.79 | 6.6436E-02 | -8.0274E-01 | 2.796E+00 | -6.772E+00 | 1.1163E+01 | -1.1566E+01 | 7.3503E+00 |
| 5 | -13.733 | -5.4504E-01 | 5.4832E+00 | -2.1597E+01 | 5.2118E+01 | -8.2792E+01 | 8.7151E+01 | -5.8756E+01 |
| 6 | -23.973 | -1.9557E-01 | 1.9805E+00 | -5.159E+00 | 5.1194E+00 | 9.4201E-01 | -6.8101E+00 | 6.3539E+00 |
| 7 | -6.4085 | 1.6978E-01 | -1.0057E+00 | 3.6857E+00 | -7.6347E+00 | 9.5976E+00 | -7.535E+00 | 3.5991E+00 |
| 8 | -0.092366 | 3.7504E-01 | -1.2052E+00 | 2.8921E+00 | -3.4123E+00 | 2.262E+00 | -8.9831E-01 | 2.1297E-01 |
| 9 | -150 | -3.9758E-01 | -3.1943E-02 | 4.4211E-01 | -3.6734E-01 | 1.4434E-01 | -3.0686E-02 | 3.3659E-03 |
| 10 | -5.0232 | -2.5077E-01 | 2.2969E-01 | -1.8174E-01 | 1.1588E-01 | -5.1794E-02 | 1.4835E-02 | -2.5743E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.0768E+03 | -9.1756E+02 |
| 2 | 3.4926E+02 | -9.8199E+01 |
| 3 | 4.1541E+01 | -1.2639E+01 |
| 4 | -2.7747E+00 | 5.1404E-01 |
| 5 | 2.3012E+01 | -3.9873E+00 |
| 6 | -2.6042E+00 | 4.1474E-01 |
| 7 | -9.5734E-01 | 1.0879E-01 |
| 8 | -2.7832E-02 | 1.5428E-03 |
| 9 | -1.399E-04 | -1.5102E-06 |
| 10 | 2.4597E-04 | -9.91435E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.294 | mm | 0.0132 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two numbers of the aspheric table have the wrong power of ten: A_8 of surface 5 is printed
  -2.1579E+00 and A_20 of surface 7 is printed 1.0879E+01. They are read as -2.1597E+01 (two digits
  exchanged as well; a free fit gives -21.596) and 1.0879E-01. As printed no light gets through at
  half the field, and with these numbers the spot is 3 µm on the axis and 23 µm there. K of surface
  6 is printed twice, -23.973 and -23.673; the first is taken, both give the same picture.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
