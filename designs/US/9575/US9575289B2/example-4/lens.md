# Miniature camera lens, 5 elements, 3.987 mm, f/2.3

- lens: US9575289B2/example-4
- source: US9575289B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.987
- f_number: 2.3
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.987 mm at
f/2.3, with a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.44433 | 0.722 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.53962 | -0.017 | air | asphere |
| 3 | infinity | 0.089 | air | stop |
| 4 | -11.74928 | 0.17 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.40094 | 0.564 | air | asphere |
| 6 | 16.60964 | 0.194 | 1.634 / 23.8 | element 3, asphere |
| 7 | 10.21639 | 0.312 | air | asphere |
| 8 | -3.06261 | 0.77 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.12392 | 0.339 | air | asphere |
| 10 | -5.96488 | 0.638 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.67163 | 0.347 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.983025 | 2.1144277E-01 | -1.5985666E-01 | 1.6543232E-01 | -1.0006688E-01 | 2.0147548E-02 | -1.4515007E-02 | 4.5597603E-03 |
| 2 | -624.9762 | -7.4987926E-03 | 4.0209497E-02 | -1.4460658E-01 | 2.8882759E-01 | -3.2602558E-01 | 1.3518664E-01 | -2.1011903E-02 |
| 4 | -201.0899 | 3.3637918E-02 | 3.6498894E-02 | 1.8525655E-01 | -6.2250114E-01 | 8.3042623E-01 | -3.9547851E-01 | -1.5751736E-03 |
| 5 | -9.685531 | 6.0014643E-02 | 5.2736071E-02 | 1.7518929E-01 | -2.8285203E-01 | 2.4906649E-01 | -6.9439875E-02 | 3.3110032E-02 |
| 6 | -1705.663 | -2.7053758E-01 | -1.7273625E-01 | 2.2019251E-01 | -2.5632464E-01 | 1.9502461E-01 | 3.6341474E-03 | 1.5251735E-02 |
| 7 | -568.4197 | -2.1263794E-01 | -9.6350801E-02 | 1.0435177E-01 | -2.8099038E-02 | 3.1153821E-02 | -3.1496613E-03 | -1.4075313E-03 |
| 8 | 5.058541 | -3.49394E-03 | 3.1212838E-02 | -1.5135765E-01 | 2.0093158E-01 | -1.0432419E-01 | 1.9114192E-02 | 2.6970775E-04 |
| 9 | -3.90392 | -1.3929282E-01 | 1.1492849E-01 | -9.9465152E-02 | 4.7404386E-02 | -8.3952823E-03 | 9.2404116E-05 | -3.0115262E-05 |
| 10 | -49.77346 | -6.0625735E-02 | -7.020377E-03 | 1.0750296E-02 | -1.120038E-03 | -2.1351911E-04 | 1.5037617E-05 | 2.9012945E-06 |
| 11 | -7.957944 | -5.7178891E-02 | 1.7590357E-02 | -5.8838015E-03 | 1.177015E-03 | -1.2412733E-04 | 4.4139992E-06 | 1.3509229E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.987 | mm | 0.0159 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.846 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
