# Miniature camera lens, 6 elements, 3.387 mm, f/2.2

- lens: US10649182B2/embodiment-1
- source: US10649182B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.387
- f_number: 2.2
- half_field_deg: 41.37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.387 mm at f/2.2, with a half field of
41.37 degrees.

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
- Half field: 41.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop in the patent, stop |
| 2 | 3.538 | 0.2 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.267 | 0.043 | air | 2 in the patent, asphere |
| 4 | 1.686 | 0.243 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 4.904 | 0.03 | air | 4 in the patent, asphere |
| 6 | 1.635 | 0.594 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -100.53 | 0.579 | air | 6 in the patent, asphere |
| 8 | -4.503 | 0.337 | 1.717 / 47.94 | 7 in the patent, element 4, asphere |
| 9 | -2.406 | 0.36 | air | 8 in the patent, asphere |
| 10 | -0.788 | 0.214 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.146 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.434 | 0.91 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.253 | 0.861 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -96.79 | -1.7714E-01 | 2.7754E-01 | -1.728E-01 | -2.6354E-02 | 4.8691E-02 | 1.9915E-01 | -2.1207E-01 |
| 3 | -8.8524 | -3.3723E-01 | 2.2972E-01 | 2.3788E-01 | -3.2741E-01 | -1.302E-01 | 1.9937E-01 | -9.5827E-02 |
| 4 | 2.0288 | -2.904E-01 | 6.5291E-02 | -5.0645E-02 | -5.2837E-02 | -1.5385E-01 | -3.4091E-01 | 2.3723E-01 |
| 5 | -112.47 | 1.9986E-01 | 3.0728E-02 | -3.7069E-01 | 4.2799E-02 | 1.903E-01 | -7.5883E-02 | 8.2619E-03 |
| 6 | 1.1826 | -1.279E-01 | 1.5723E-01 | -2.6814E-01 | 1.6261E-02 | 2.4943E-01 | -1.8949E-01 | 1.1439E-02 |
| 7 | -116.27 | -8.0559E-02 | -8.8336E-03 | -2.4963E-02 | -2.7888E-02 | 9.2005E-02 | -3.9053E-02 | -1.4784E-02 |
| 8 | -9.4902 | -1.1736E-01 | -3.7614E-02 | 4.0228E-03 | 4.9478E-03 | 4.6975E-02 | 4.7197E-02 | -5.7939E-02 |
| 9 | 3.1162 | -8.3161E-02 | 2.023E-02 | -6.9195E-03 | 4.5914E-03 | 4.9283E-02 | 3.0344E-02 | -3.5255E-02 |
| 10 | -5.1862 | -1.624E-01 | 1.8996E-02 | -3.732E-02 | 1.8092E-02 | 3.2928E-02 | -1.3365E-03 | -1.6428E-02 |
| 11 | -5.3867 | -5.2452E-02 | -1.3251E-02 | 1.2179E-02 | 4.3355E-03 | 1.5528E-03 | 8.6576E-04 | -5.5265E-04 |
| 12 | -13.917 | -1.2166E-01 | 2.0745E-02 | 1.7169E-03 | 2.2101E-05 | -8.0293E-05 | -2.3356E-05 | 4.2476E-06 |
| 13 | -5.1884 | -5.8632E-02 | 1.5037E-02 | -2.8577E-03 | 2.4442E-04 | 7.7236E-07 | -1.6603E-06 | 5.6608E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.387 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.37 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
