# Miniature camera lens, 6 elements, 4.293 mm, f/2.2

- lens: US10914922B2/embodiment-1
- source: US10914922B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.293
- f_number: 2.2
- half_field_deg: 41.92
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.293 mm at f/2.2, with a half field of
41.92 degrees.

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
- Half field: 41.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.017 | 0.49 | 1.5891 / 61.25 | 1 in the patent, element 1, asphere |
| 3 | 77.72 | 0.04 | air | 2 in the patent, asphere |
| 4 | 6.328 | 0.23 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.101 | 0.327 | air | 4 in the patent, asphere |
| 6 | -4.906 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -8.412 | 0.171 | air | 6 in the patent, asphere |
| 8 | 706.742 | 0.576 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -9.63 | 0.642 | air | 8 in the patent, asphere |
| 10 | -13.89 | 0.494 | 1.713 / 53.85 | 9 in the patent, element 5, asphere |
| 11 | -2.278 | 0.817 | air | 10 in the patent, asphere |
| 12 | -1.786 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.581 | 0.215 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.6485E-04 | 1.2384E-02 | -2.1572E-02 | 8.1881E-03 | 7.8808E-03 | -5.138E-03 | 0 |
| 3 | 0 | 4.3497E-02 | -3.8431E-02 | 1.2197E-02 | 1.1341E-02 | 5.8752E-03 | -5.1949E-03 | -2.2164E-03 |
| 4 | 7.8114 | 6.1964E-03 | -2.7454E-02 | 1.8396E-02 | 1.555E-02 | -3.7758E-04 | -3.7194E-03 | -2.282E-03 |
| 5 | 0 | -5.6317E-02 | -2.4608E-03 | -7.825E-03 | 2.2413E-04 | 7.6164E-03 | 5.0002E-03 | -5.1357E-03 |
| 6 | 15.053 | -3.9858E-02 | 5.0899E-02 | -1.3155E-02 | -1.8241E-03 | 7.0917E-04 | 1.2959E-03 | 2.581E-03 |
| 7 | 29.477 | -2.6513E-02 | 8.705E-02 | 1.3232E-02 | -1.3843E-02 | 1.285E-04 | -6.2033E-03 | 3.9355E-03 |
| 8 | 0 | -8.153E-02 | 4.467E-02 | -3.8289E-03 | -1.3565E-03 | 4.684E-04 | -1.6851E-04 | -1.7864E-04 |
| 9 | 0 | -6.4166E-02 | -1.9638E-03 | -3.7137E-03 | 3.2562E-03 | -7.6447E-04 | -2.9354E-05 | 1.0106E-04 |
| 10 | 0 | -7.5809E-03 | 3.5328E-04 | -2.6072E-03 | 2.2727E-04 | 3.8338E-05 | -2.4079E-07 | 5.46E-08 |
| 11 | -0.34162 | 3.3299E-02 | 3.4036E-03 | -1.8631E-03 | 2.622E-04 | -1.2218E-06 | -9.9478E-07 | -1.244E-07 |
| 12 | -4.2372 | -3.299E-02 | 7.1189E-03 | 3.7501E-05 | -7.0033E-05 | -5.2882E-06 | 1.4834E-06 | -6.4864E-08 |
| 13 | 3.3199 | -3.065E-02 | 3.289E-03 | -2.3501E-04 | 5.7607E-06 | -4.9448E-06 | 8.083E-07 | -3.9449E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.293 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
