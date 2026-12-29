# Miniature camera lens, 6 elements, 2.576 mm

- lens: US9235200B2/example-6
- source: US9235200B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.576
- f_number: 1.98
- half_field_deg: 45.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.576 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.58688 | 0.25 | 1.63351 / 23.63 | element 1, asphere |
| 2 | 1.32726 | 0.367 | air | asphere |
| 3 | infinity | -0.03 | air | stop |
| 4 | 2.43954 | 0.5 | 1.54492 / 55.89 | element 2, asphere |
| 5 | -2.14381 | 0.315 | air | asphere |
| 6 | -2.27435 | 0.22 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 51.26493 | 0.121 | air | asphere |
| 8 | -3.84835 | 0.416 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -24.28973 | 0.08 | air | asphere |
| 10 | 7.72321 | 0.615 | 1.54492 / 55.89 | element 5, asphere |
| 11 | -1.02648 | 0.08 | air | asphere |
| 12 | 0.94682 | 0.351 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.5228 | 0.527 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.20681301 | 1.2238489E-02 | -2.9914007E-02 | 5.42669E-01 | -1.0199425E+00 | 2.7579081E-01 | 1.5533398E+00 | -2.0090119E+00 |
| 2 | -10.6128865 | 6.330017E-02 | 2.2999473E-01 | 1.7705378E+00 | -2.4029223E+00 | -1.0527443E+01 | 3.7353845E+01 | -4.4224487E+01 |
| 4 | -5.8288637 | -1.6575348E-02 | 2.8715381E-01 | -9.9202486E-01 | 2.1259734E+00 | -4.1838918E-01 | -5.2063938E+00 | 7.7224974E+00 |
| 5 | -12.087637 | 8.4790249E-03 | -3.0454663E-01 | -7.8819849E-02 | 5.6846878E-01 | -2.4902781E-01 | -1.2272922E+00 | 2.1201359E+00 |
| 6 | -15.100718 | -1.4321899E-02 | -8.9790566E-01 | 1.5096196E+00 | -2.9790469E+00 | 7.6542658E-01 | 9.8005017E+00 | -1.5407844E+01 |
| 7 | 48.999998 | 9.1706117E-02 | -1.2824542E+00 | 2.6951911E+00 | -2.7064145E+00 | 1.2189171E+00 | -4.5102984E-01 | 6.447277E-01 |
| 8 | 2.4991812 | 3.41616E-02 | -3.9588189E-01 | -6.8834784E-01 | 5.968383E+00 | -8.7533097E+00 | 2.3613819E+00 | 3.2572425E+00 |
| 9 | -51.000009 | -3.0771303E-01 | 8.7915066E-02 | -1.451068E+00 | 3.5695438E+00 | -1.8274358E+00 | -7.704106E-01 | -1.071773E-01 |
| 10 | -43.963409 | -1.8915574E-01 | -1.1051689E-01 | -7.7910213E-02 | 5.6509147E-01 | -2.6733544E-02 | -3.6448885E-01 | -1.6167794E-01 |
| 11 | -1.99592669 | -3.0733457E-01 | 1.0658757E+00 | -1.2777595E+00 | 2.7732551E-01 | 3.3217286E-01 | -1.860301E-02 | -1.1350534E-01 |
| 12 | -1.67073619 | -2.120273E-01 | -3.3597674E-01 | -1.0016037E-01 | 5.2260376E-01 | -3.7782976E-01 | 1.4173604E-01 | -3.2888288E-02 |
| 13 | -2.9903981 | 1.4313275E-01 | -7.8079108E-01 | 7.5062828E-01 | -2.4072408E-01 | -6.3675361E-02 | 6.6408247E-02 | -1.6239569E-02 |

| surface | A10 |
|---|---|
| 1 | 5.7420428E-01 |
| 2 | 1.8424894E+01 |
| 4 | -3.5467311E+00 |
| 5 | -1.1857967E+00 |
| 6 | 6.675199E+00 |
| 7 | -4.035238E-01 |
| 8 | -1.7851079E+00 |
| 9 | 5.6236861E-01 |
| 10 | 2.1063395E-01 |
| 11 | 3.0113158E-02 |
| 12 | 4.0372371E-03 |
| 13 | 1.1258179E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.576 | mm | 0.0103 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.108 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
