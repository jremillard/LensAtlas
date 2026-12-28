# Miniature camera lens, 6 elements, 3.805 mm, f/2.1

- lens: US10598896B2/embodiment-2
- source: US10598896B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.805
- f_number: 2.1
- half_field_deg: 38.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.805 mm at f/2.1, with a half field of
38.19 degrees.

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
- Half field: 38.185 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.108 | 0.25 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.443 | 0.047 | air | 2 in the patent, asphere |
| 4 | 1.446 | 0.628 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -17.578 | 0.685 | air | 4 in the patent, asphere |
| 6 | -5.22 | 0.474 | 1.9229 / 20.88 | 5 in the patent, element 3, asphere |
| 7 | 17.911 | 0.154 | air | 6 in the patent, asphere |
| 8 | -2.532 | 0.396 | 1.8014 / 45.45 | 7 in the patent, element 4, asphere |
| 9 | -1.728 | 0.03 | air | 8 in the patent, asphere |
| 10 | 4.114 | 0.739 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -4.269 | 0.639 | air | 10 in the patent, asphere |
| 12 | -1.77 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 5.992 | 0.17 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.968 | 9.3808E-03 | -3.0378E-02 | -3.2041E-02 | 2.9995E-02 | 2.622E-02 | -6.305E-02 | 3.0784E-02 |
| 3 | -5.3889 | -8.1703E-03 | -1.9135E-02 | -6.535E-02 | 8.5908E-02 | -5.0698E-02 | 9.8894E-03 | 4.0056E-03 |
| 4 | -4.2841 | 4.6478E-02 | 1.8395E-02 | -3.1253E-02 | 2.7789E-02 | -6.1784E-03 | 9.399E-04 | -1.7254E-03 |
| 5 | 0 | -2.5535E-02 | 1.1397E-02 | 2.2754E-02 | -4.4005E-02 | 3.7982E-02 | -1.6825E-02 | 1.0861E-03 |
| 6 | 0 | -1.7965E-01 | 8.7346E-03 | 5.1853E-02 | -7.6896E-02 | 5E-03 | 6.6483E-02 | -3.6337E-02 |
| 7 | 0 | -1.5776E-01 | 5.7907E-02 | -1.6183E-02 | 2.6298E-03 | 3.3272E-03 | -9.9965E-04 | 2.4196E-05 |
| 8 | 1.7334 | 4.6096E-02 | -9.7224E-03 | 2.0065E-02 | 1.3106E-03 | -2.2238E-03 | -4.4222E-04 | 3.2958E-04 |
| 9 | -2.8918 | -3.2738E-02 | 1.6E-02 | 6.1291E-03 | -1.007E-03 | 5.8342E-05 | 2.3793E-04 | -1.0993E-04 |
| 10 | 0 | -3.55E-02 | 2.5124E-03 | 1.3814E-03 | -1.7651E-04 | -6.1597E-05 | 9.6867E-07 | 7.9087E-07 |
| 11 | 0 | 2.2883E-03 | 4.9603E-03 | 2.4206E-04 | -1.1817E-04 | -3.6545E-05 | -1.9305E-06 | 9.7277E-07 |
| 12 | -2.6383 | -2.773E-02 | 5.6939E-03 | 5.354E-04 | -1.004E-04 | -1.2395E-05 | -1.0702E-06 | 6.5125E-07 |
| 13 | 0.22294 | -2.6558E-02 | 2.2143E-03 | -3.3428E-05 | -1.1168E-05 | -2.9712E-06 | 3.9112E-08 | 4.6597E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.805 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.185 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
