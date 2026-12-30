# Camera lens, 6 elements, 12.312 mm, f/2.37

- lens: US11782237B2/table-9
- source: US11782237B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.312
- f_number: 2.37
- half_field_deg: 31.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 12.312 mm at f/2.37, with a half field of
31.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.684 behind surface 9, as printed in the patent. The patent counts it from the front of the
  first lens: 3.263 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.263 | air | printed place of the stop |
| 2 | 9.245 | 0.882 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -5.95 | 0.03 | air | 2 in the patent, asphere |
| 4 | 13.458 | 0.365 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 7.234 | 0.187 | air | 4 in the patent, asphere |
| 6 | -6.008 | 0.51 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1207.698 | 0.281 | air | 6 in the patent, asphere |
| 8 | -147.232 | 0.324 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 24.92 | 0.587 | air | 8 in the patent, asphere |
| 10 | 6.953 | 0.95 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -20.511 | 6.2 | air | 10 in the patent, asphere |
| 12 | -16.92 | 2.368 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 9.972 | 1.306 | air | 12 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.4001 | -3.5574E-03 | -2.4809E-04 | -1.2552E-04 | 2.6197E-05 | 4.1476E-06 | -3.4002E-06 | 7.189E-07 |
| 3 | -1.9552 | 5.0884E-03 | -3.8071E-04 | -2.141E-04 | 5.6209E-05 | -7.7899E-06 | 2.9815E-07 | 8.8736E-08 |
| 4 | -99 | -8.5688E-03 | -2.2825E-03 | 2.1393E-03 | -9.5743E-04 | 2.4655E-04 | -3.6352E-05 | 2.971E-06 |
| 5 | -19.422 | -6.9784E-03 | -2.9506E-03 | 2.2026E-03 | -8.939E-04 | 2.3996E-04 | -4.048E-05 | 4.0997E-06 |
| 6 | -1.0581 | 3.6713E-02 | -9.8227E-03 | 2.8193E-03 | -6.0581E-04 | 1.0959E-04 | -1.7844E-05 | 2.1905E-06 |
| 7 | -105 | 1.5815E-02 | -4.727E-03 | 1.2059E-03 | -2.064E-04 | 2.4855E-05 | -2.2965E-06 | 1.0643E-07 |
| 8 | -92.485 | -1.7411E-02 | 1.1432E-02 | -3.4633E-03 | 7.0205E-04 | -8.9953E-05 | 6.3927E-06 | -1.8765E-07 |
| 9 | -34.351 | -2.0469E-02 | 1.193E-02 | -3.4514E-03 | 6.9658E-04 | -9.4953E-05 | 7.7224E-06 | -2.7344E-07 |
| 10 | 3.7447 | -9.6295E-03 | 2.4079E-03 | -4.6264E-04 | 7.6337E-05 | -9.2167E-06 | 7.2787E-07 | -3.1844E-08 |
| 11 | 19.716 | 1.5377E-03 | 1.2046E-04 | 1.1981E-04 | -2.3543E-05 | 3.4615E-06 | -2.3793E-07 | 4.6188E-09 |
| 12 | 4.8636 | -3.5799E-03 | 1.1253E-04 | -4.4452E-06 | 2.7116E-07 | -9.7174E-09 | 2.5625E-10 | -3.4915E-12 |
| 13 | -6.7531 | -2.1525E-03 | 1.0434E-04 | -4.9954E-06 | 2.0226E-07 | -6.5265E-09 | 1.5478E-10 | -2.4595E-12 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -6.9008E-08 | 2.5927E-09 |
| 3 | -1.4564E-08 | 6.9566E-10 |
| 4 | -1.1813E-07 | 1.4694E-09 |
| 5 | -2.2763E-07 | 5.3317E-09 |
| 6 | -1.6122E-07 | 5.1595E-09 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 3.5195E-10 | -2.6705E-20 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 2.3185E-14 | -9.7287E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.312 | mm | 0.0492 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.04 deg | 7.5 | mm | 0.15 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.684 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the fourth and the
  fifth lens, and the printed distance of 3.263 leads there. At half to two thirds of the field the
  light spot is now 28 micrometers (rms radius); before, it was 1098.
