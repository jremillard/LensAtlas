# Miniature camera lens, 6 elements, 3.364 mm, f/2.74

- lens: US12222470B2/embodiment-3
- source: US12222470B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.364
- f_number: 2.74
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.364 mm at f/2.74, with a half field
of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.018 | air | stop in the patent, stop |
| 2 | 1.499 | 0.407 | 1.5396 / 52.34 | 1 in the patent, element 1, asphere |
| 3 | 6.337 | 0.419 | air | 2 in the patent, asphere |
| 4 | 10.944 | 0.3 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.642 | 0.116 | air | 4 in the patent, asphere |
| 6 | 4.656 | 0.411 | 1.5352 / 56.09 | 5 in the patent, element 3, asphere |
| 7 | -51.688 | 0.182 | air | 6 in the patent, asphere |
| 8 | -1.373 | 0.3 | 1.6605 / 20.17 | 7 in the patent, element 4, asphere |
| 9 | -1.761 | 0.05 | air | 8 in the patent, asphere |
| 10 | 3.966 | 0.534 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -10.878 | 0.05 | air | 10 in the patent, asphere |
| 12 | 0.994 | 0.442 | 1.5603 / 39.39 | 11 in the patent, element 6, asphere |
| 13 | 0.717 | 0.363 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5163 / 64.14 | 13 in the patent |
| 15 | infinity | 0.651 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.9978E-03 | -1.1522E-01 | 1.9725E+00 | -2.2989E+01 | 1.523E+02 | -6.0921E+02 | 1.4457E+03 |
| 3 | 0 | -5.37E-02 | -5.0508E-02 | 7.7696E-03 | -2.6063E+00 | 1.9313E+01 | -7.5052E+01 | 1.6223E+02 |
| 4 | 0 | -1.8185E-01 | 1.8856E-01 | -2.3859E+00 | 1.3054E+01 | -4.5558E+01 | 9.7682E+01 | -1.2557E+02 |
| 5 | 0 | -1.7273E-01 | 6.1433E-01 | -3.1644E+00 | 1.0658E+01 | -2.2902E+01 | 3.1142E+01 | -2.5965E+01 |
| 6 | 0 | -1.6994E-01 | 4.8704E-01 | -1.6443E+00 | 2.9456E+00 | -1.9003E+00 | -1.7961E+00 | 3.9291E+00 |
| 7 | 0 | -1.7496E-01 | 4.8987E-01 | -1.4075E+00 | 2.4091E+00 | -2.2558E+00 | 5.903E-01 | 9.3733E-01 |
| 8 | -0.11602 | -2.4015E-01 | 2.2359E+00 | -7.4717E+00 | 1.6943E+01 | -2.543E+01 | 2.4686E+01 | -1.4792E+01 |
| 9 | 0.12408 | -4.0843E-01 | 1.7491E+00 | -4.5168E+00 | 7.9973E+00 | -9.2257E+00 | 6.8336E+00 | -3.1179E+00 |
| 10 | 2.6269 | 1.9399E-01 | -4.637E-01 | 4.7305E-01 | -2.3382E-01 | -1.4183E-02 | 6.9971E-02 | -3.1107E-02 |
| 11 | 16.585 | 4.9335E-01 | -1.1398E+00 | 1.5097E+00 | -1.2408E+00 | 6.5019E-01 | -2.1857E-01 | 4.5686E-02 |
| 12 | -2.8085 | -3.4166E-01 | -3.1026E-02 | 2.4297E-01 | -1.6661E-01 | 5.4933E-02 | -9.7335E-03 | 8.5567E-04 |
| 13 | -3.1562 | -2.8641E-01 | 2.0302E-01 | -1.0017E-01 | 3.1322E-02 | -5.08E-03 | 1.855E-05 | 1.4E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.876E+03 | 1.0244E+03 |
| 3 | -1.8769E+02 | 9.081E+01 |
| 4 | 8.8571E+01 | -2.5974E+01 |
| 5 | 1.211E+01 | -2.4048E+00 |
| 6 | -2.5215E+00 | 5.6583E-01 |
| 7 | -9.0841E-01 | 2.4384E-01 |
| 8 | 4.9498E+00 | -7.0577E-01 |
| 9 | 7.9458E-01 | -8.6587E-02 |
| 10 | 5.8201E-03 | -4.1292E-04 |
| 11 | -5.3984E-03 | 2.7489E-04 |
| 12 | -2.2573E-05 | -8.2424E-07 |
| 13 | -2.1738E-05 | 1.0786E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.364 | mm | 0.0135 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.534 | mm | 0.0283 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.263 | mm | 0.0421 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.001 | mm | 0.064 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.591 | mm | 0.109 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.499 | mm | 0.044 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.738 | mm | 0.0859 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 2.671 | mm | 0.0534 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 2.21328): the printed height is that without distortion.
