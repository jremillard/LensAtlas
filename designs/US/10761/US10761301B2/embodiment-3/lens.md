# Miniature camera lens, 6 elements, 3.381 mm, f/2

- lens: US10761301B2/embodiment-3
- source: US10761301B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.381
- f_number: 2
- half_field_deg: 40.89
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.381 mm at f/2, with a half field of
40.89 degrees.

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
- Half field: 40.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop in the patent, stop |
| 2 | 2.767 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.485 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.568 | 0.631 | 1.835 / 42.725 | 3 in the patent, element 2, asphere |
| 5 | 10.501 | 0.154 | air | 4 in the patent, asphere |
| 6 | 7.089 | 0.319 | 1.661 / 20.373 | 5 in the patent, element 3, asphere |
| 7 | 8.84 | 0.365 | air | 6 in the patent, asphere |
| 8 | -4.519 | 0.54 | 1.816 / 46.621 | 7 in the patent, element 4, asphere |
| 9 | -2.428 | 0.289 | air | 8 in the patent, asphere |
| 10 | -1.139 | 0.342 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -1.402 | 0.035 | air | 10 in the patent, asphere |
| 12 | 2.224 | 0.689 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.317 | 0.774 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.1362 | -1.5263E-01 | 1.2192E-01 | -9.347E-02 | -1.462E-02 | 5.6364E-02 | 1.6135E-02 | -3.0941E-02 |
| 3 | -7.3936 | -1.641E-01 | 1.9549E-01 | -6.7936E-02 | -2.1719E-01 | 1.3227E-01 | 2.1302E-01 | -1.8434E-01 |
| 4 | 0.80374 | -1.896E-01 | 2.1178E-01 | -9.7462E-02 | -1.5996E-01 | 4.8559E-02 | 2.1316E-01 | -1.7325E-01 |
| 5 | -48.869 | -5.0541E-02 | 4.0708E-02 | 1.8047E-02 | -7.4936E-02 | -6.177E-03 | -7.05E-02 | 6.4703E-02 |
| 6 | 16.849 | -1.412E-01 | 2.0113E-02 | 2.5955E-02 | 7.7874E-02 | -2.7554E-01 | 5.0573E-02 | 1.1452E-01 |
| 7 | 52.203 | -7.4378E-02 | 2.1032E-02 | 4.0671E-02 | 2.3615E-02 | -2.6796E-02 | -7.5086E-02 | 9.9578E-02 |
| 8 | 0 | -1.1995E-01 | -5.044E-03 | 1.0391E-02 | 4.8659E-04 | 1.5112E-02 | -3.4076E-02 | 1.7466E-02 |
| 9 | 1.9928 | -1.1869E-01 | 4.5184E-02 | 1.453E-02 | -9.5945E-03 | -6.384E-03 | 2.2345E-03 | 1.5993E-03 |
| 10 | -4.83 | -7.7252E-02 | 6.0068E-02 | -2.7348E-02 | -8.8525E-03 | 4.4063E-05 | 8.3639E-04 | 3.3501E-04 |
| 11 | -5.1192 | 8.0294E-02 | -3.8816E-02 | 1.7962E-03 | 1.1744E-03 | 2.1382E-04 | 7.6495E-05 | -4.3936E-05 |
| 12 | -8.9526 | -1.1518E-01 | 2.0635E-02 | -6.4615E-05 | -2.8746E-05 | -1.4E-05 | -4.8257E-06 | 5.4899E-07 |
| 13 | -6.6652 | -5.3074E-02 | 1.1398E-02 | -2.392E-03 | 2.773E-04 | -8.3742E-06 | -2.1594E-06 | 1.9262E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.381 | mm | 0.0135 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.89 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
