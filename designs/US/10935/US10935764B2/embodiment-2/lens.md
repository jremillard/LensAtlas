# Miniature camera lens, 6 elements, 4.26 mm, f/2.2

- lens: US10935764B2/embodiment-2
- source: US10935764B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.2
- half_field_deg: 42.33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.26 mm at f/2.2, with a half field of
42.33 degrees.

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
- Half field: 42.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop in the patent, stop |
| 2 | 1.967 | 0.46 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 9.01 | 0.04 | air | 2 in the patent, asphere |
| 4 | 5.131 | 0.216 | 1.8467 / 23.78 | 3 in the patent, element 2, asphere |
| 5 | 3.843 | 0.406 | air | 4 in the patent, asphere |
| 6 | -4.003 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -12.637 | 0.081 | air | 6 in the patent, asphere |
| 8 | 5.853 | 0.485 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -19.093 | 0.68 | air | 8 in the patent, asphere |
| 10 | 10.495 | 0.604 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.021 | 0.759 | air | 10 in the patent, asphere |
| 12 | -1.979 | 0.33 | 1.7292 / 54.68 | 11 in the patent, element 6, asphere |
| 13 | 6.961 | 0.233 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.21198 | 1.2223E-02 | 8.608E-03 | -1.6711E-02 | 1.8724E-02 | -4.3302E-03 | -1.9495E-03 | 3.0442E-03 |
| 3 | -411.94 | -9.8746E-03 | -2.9976E-03 | 2.9985E-02 | -8.7876E-04 | -1.0958E-02 | 1.298E-02 | -1.6897E-04 |
| 4 | -74.694 | -3.115E-02 | 5.5428E-03 | 1.9274E-02 | 9.9069E-03 | -5.2027E-03 | -7.6277E-03 | 4.53E-03 |
| 5 | 1.2675 | -5.9321E-02 | 3.126E-03 | 1.1638E-02 | -1.0591E-02 | -7.361E-03 | 7.7111E-03 | -5.5357E-03 |
| 6 | 11.475 | -1.3746E-02 | -3.878E-02 | -5.5419E-03 | 2.7582E-02 | -1.351E-02 | -3.2558E-02 | 2.7609E-02 |
| 7 | 89.584 | -6.4278E-02 | 3.2297E-02 | 1.9087E-02 | -1.6106E-02 | 4.5135E-03 | -2.7519E-03 | 2.1876E-03 |
| 8 | -56.517 | -1.1542E-01 | 5.3499E-02 | -3.1241E-03 | -2.7471E-03 | 1.0103E-04 | 5.6029E-04 | 1.1332E-05 |
| 9 | 108.13 | -9.1668E-02 | -1.2228E-03 | 1.9024E-03 | 1.9573E-03 | -1.0888E-03 | -6.8364E-05 | 5.82E-04 |
| 10 | 0 | -3.2781E-02 | 5.3805E-03 | -3.799E-03 | 4.3697E-04 | -5.9985E-05 | -1.3391E-05 | 6.7622E-06 |
| 11 | -0.36801 | 4.2269E-02 | 4.1181E-03 | -1.9043E-03 | 2.6861E-04 | -2.1025E-06 | 2.9616E-08 | -2.0432E-07 |
| 12 | -4.6077 | -4.0514E-02 | 7.7484E-03 | 9.7359E-05 | -6.5294E-05 | -6.8323E-06 | 1.4109E-06 | -5.2073E-08 |
| 13 | 3.8237 | -3.5975E-02 | 3.916E-03 | -2.6871E-04 | 4.2614E-06 | -4.4022E-06 | 8.1034E-07 | -4.025E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
