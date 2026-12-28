# Wide-angle lens, 5 elements, 2.586 mm, f/2.28

- lens: US11774711B2/embodiment-3
- source: US11774711B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.586
- f_number: 2.28
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.586 mm at f/2.28, with a half field
of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.022 | air | stop in the patent, stop |
| 2 | 3.51 | 0.487 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | -10.245 | 0.321 | air | 2 in the patent, asphere |
| 4 | 2.49 | 0.27 | 1.6612 / 20.5 | 3 in the patent, element 2, asphere |
| 5 | 2.842 | 0.215 | air | 4 in the patent, asphere |
| 6 | -1.927 | 0.695 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -0.851 | 0.03 | air | 6 in the patent, asphere |
| 8 | 1.772 | 0.3 | 1.6612 / 20.5 | 7 in the patent, element 4, asphere |
| 9 | 0.991 | 0.358 | air | 8 in the patent, asphere |
| 10 | 1.405 | 0.32 | 1.6397 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 1.003 | 0.518 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.225 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 15.836 | -1.9106E-01 | 9.7574E-01 | -1.3649E+01 | 9.0016E+01 | -3.2991E+02 | 6.2877E+02 | -4.8606E+02 |
| 3 | 3.7737 | -2.6147E-01 | 4.3394E-01 | -3.3849E+00 | 1.4077E+01 | -3.2419E+01 | 3.8867E+01 | -1.8182E+01 |
| 4 | 6.3114 | -3.2484E-01 | 1.7626E-01 | -2.0462E+00 | 6.0709E+00 | -1.1088E+01 | 1.1857E+01 | -5.3064E+00 |
| 5 | 3.4288 | -1.8967E-01 | 5.9747E-01 | -2.8853E+00 | 6.6536E+00 | -9.0374E+00 | 7.511E+00 | -3.4947E+00 |
| 6 | -0.64983 | -8.2452E-02 | 1.1969E+00 | -3.5345E+00 | 5.9E+00 | -5.5366E+00 | 2.7854E+00 | -5.9231E-01 |
| 7 | -0.65259 | 2.4302E-01 | 1.0479E+00 | -7.697E+00 | 2.341E+01 | -4.1622E+01 | 4.59E+01 | -3.0846E+01 |
| 8 | -54.793 | 6.6798E-01 | -1.8352E+00 | 2.2881E+00 | -1.7413E+00 | 7.728E-01 | -1.7409E-01 | 1.1445E-02 |
| 9 | -11.158 | 5.4415E-01 | -1.6181E+00 | 2.1514E+00 | -1.8205E+00 | 1.0021E+00 | -3.5053E-01 | 7.472E-02 |
| 10 | -4.7965 | -2.1794E-01 | -9.1875E-02 | 1.4242E-01 | -5.3355E-02 | 6.8653E-03 | 7.898E-04 | -3.7466E-04 |
| 11 | -1.1287 | -5.2442E-01 | 3.0857E-01 | -1.059E-01 | 2.3609E-02 | -4.656E-03 | 1.0371E-03 | -1.8944E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 6.8128E-01 | 0 |
| 6 | 0 | 0 |
| 7 | 1.1609E+01 | -1.8768E+00 |
| 8 | 1.2664E-03 | 0 |
| 9 | -8.8431E-03 | 4.456E-04 |
| 10 | 4.7247E-05 | -2.1832E-06 |
| 11 | 1.9839E-05 | -8.5608E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.586 | mm | 0.0103 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 2.911 | mm | 0.0582 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.71497): printed surfaces give about 2.72 at 50 degrees, not
  2.911; surfaces agree with the inflexion-point table.
