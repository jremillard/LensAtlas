# Wide-angle lens, 6 elements, 2.934 mm, f/2.2

- lens: US11209612B2/embodiment-2
- source: US11209612B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.934
- f_number: 2.2
- half_field_deg: 47.73
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 2.934 mm at f/2.2, with a half field of 47.73
degrees.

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
- Half field: 47.725 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 6.006 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 20.233 | 0.098 | air | 2 in the patent, asphere |
| 4 | -4.738 | 0.474 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -2.389 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.029 | 0.323 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.114 | 0.389 | air | 6 in the patent, asphere |
| 8 | -6.197 | 0.48 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.654 | 0.241 | air | 8 in the patent, asphere |
| 10 | -0.744 | 0.319 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.244 | 0.119 | air | 10 in the patent, asphere |
| 12 | 0.934 | 0.665 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.022 | 1.031 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.42945 | -4.4332E-02 | 1.2184E-01 | -1.8164E-01 | -2.3447E-01 | 2.5231E-01 | 2.9261E-01 | 7.9685E-02 |
| 3 | 0 | 1.0263E-01 | 8.4413E-02 | -1.1534E-02 | -3.7043E-01 | -1.1526E-01 | 5.89E-02 | 2.4656E-02 |
| 4 | -0.099981 | 1.4759E-01 | -2.7278E-02 | -1.217E-01 | -1.3166E-01 | -1.7395E-02 | -1.2049E-01 | -4.4148E-01 |
| 5 | -0.02109 | -1.1219E-01 | 1.7532E-01 | -4.5372E-01 | 4.4403E-01 | -1.2696E-01 | -4.7381E-01 | 4.6229E-01 |
| 6 | -8.0062 | -7.9092E-02 | -1.0754E-01 | 1.4251E-01 | -2.8827E-01 | -1.341E-01 | 3.6657E-01 | -1.5154E-01 |
| 7 | -4.0441 | -6.8885E-02 | -1.1356E-01 | 2.6943E-02 | -1.541E-01 | 2.787E-01 | -3.7609E-01 | 1.9924E-01 |
| 8 | 0 | -9.1115E-02 | 9.0956E-02 | 1.3603E-02 | -4.593E-02 | -2.0649E-02 | 4.4145E-02 | 1.1078E-02 |
| 9 | 0.88493 | -6.4711E-02 | 7.6904E-02 | 2.0691E-02 | -8.7582E-03 | 2.4274E-03 | -3.0523E-03 | 2.8261E-02 |
| 10 | -4.7356 | 5.4436E-03 | -1.1889E-02 | -1.3737E-02 | -3.8189E-03 | -1.3106E-03 | 6.9109E-03 | -8.2636E-03 |
| 11 | -6.6759 | 3.3032E-02 | -4.1299E-03 | 3.1817E-04 | -1.0746E-03 | -1.9419E-04 | 1.685E-04 | 9.2124E-05 |
| 12 | -3.8737 | -5.9165E-02 | 3.8376E-03 | 2.2853E-04 | 1.7395E-05 | 2.6874E-06 | -1.9029E-07 | -1.0304E-07 |
| 13 | -3.2838 | -4.1961E-02 | 5.2471E-03 | -5.3895E-04 | 1.3406E-05 | 7.7727E-07 | 1.9953E-09 | -9.3325E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.934 | mm | 0.0117 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.725 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
