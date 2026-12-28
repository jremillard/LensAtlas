# Miniature camera lens, 6 elements, 5.945 mm, f/1.91

- lens: US11835688B2/embodiment-3
- source: US11835688B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.945
- f_number: 1.91
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.945 mm at f/1.91, with a half field
of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.307 | air | stop in the patent, stop |
| 2 | 2.559 | 0.782 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 11.721 | 0.112 | air | 2 in the patent, asphere |
| 4 | 9.774 | 0.3 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.981 | 0.666 | air | 4 in the patent, asphere |
| 6 | 13.372 | 0.405 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 39.852 | 0.436 | air | 6 in the patent, asphere |
| 8 | 15.884 | 0.604 | 1.5876 / 29.04 | 7 in the patent, element 4, asphere |
| 9 | 5.33 | 0.306 | air | 8 in the patent, asphere |
| 10 | 4.578 | 1.609 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | -13.98 | 0.306 | air | 10 in the patent, asphere |
| 12 | 5.204 | 0.632 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.784 | 0.5 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.432 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0677 | 4.7323E-03 | 3.4573E-03 | -1.0617E-02 | 1.5522E-02 | -1.4805E-02 | 8.6156E-03 | -3.0424E-03 |
| 3 | -86.18 | -3.1762E-02 | 1.2852E-02 | 2.1211E-03 | -1.0746E-02 | 1.0283E-02 | -5.9874E-03 | 2.1692E-03 |
| 4 | 18.506 | -4.8933E-02 | 2.8562E-02 | 1.6347E-03 | -1.363E-02 | 1.2598E-02 | -7.1326E-03 | 2.7955E-03 |
| 5 | -3.0861 | -1.4961E-02 | 1.2513E-02 | 2.2384E-02 | -5.3671E-02 | 6.7833E-02 | -5.4527E-02 | 2.7561E-02 |
| 6 | 73.43 | -2.5976E-02 | 1.6722E-02 | -4.883E-02 | 8.2644E-02 | -9.4473E-02 | 7.0269E-02 | -3.2482E-02 |
| 7 | -31.497 | -3.0513E-02 | 7.8311E-03 | -2.419E-03 | -1.3437E-02 | 2.1168E-02 | -1.6734E-02 | 7.7396E-03 |
| 8 | -98.196 | -5.0847E-02 | 1.9051E-02 | 1.0839E-03 | -1.8368E-02 | 2.0503E-02 | -1.2592E-02 | 4.5584E-03 |
| 9 | 4.0543 | -8.0249E-02 | 3.1754E-02 | -1.4736E-02 | 5.984E-03 | -2.0064E-03 | 5.0587E-04 | -8.4957E-05 |
| 10 | 0.13691 | -3.2993E-02 | 1.2428E-03 | 1.9794E-03 | -2.4192E-03 | 1.2866E-03 | -4.1043E-04 | 7.9777E-05 |
| 11 | -43.13 | 1.5141E-03 | 3.0355E-03 | -2.2852E-03 | 6.1691E-04 | -1.0603E-04 | 1.2318E-05 | -9.1878E-07 |
| 12 | -39.475 | -8.6609E-02 | 2.6401E-02 | -5.5236E-03 | 8.0264E-04 | -7.6325E-05 | 4.6259E-06 | -1.723E-07 |
| 13 | -5.7346 | -4.1725E-02 | 1.1551E-02 | -2.3275E-03 | 3.1015E-04 | -2.6414E-05 | 1.4183E-06 | -4.6406E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.8595E-04 | -4.693E-05 |
| 3 | -4.4412E-04 | 3.9096E-05 |
| 4 | -6.662E-04 | 7.1374E-05 |
| 5 | -7.9027E-03 | 9.8591E-04 |
| 6 | 8.4691E-03 | -9.4029E-04 |
| 7 | -1.9915E-03 | 2.2711E-04 |
| 8 | -9.1206E-04 | 7.8084E-05 |
| 9 | 8.1907E-06 | -3.4092E-07 |
| 10 | -8.6812E-06 | 4.0303E-07 |
| 11 | 3.9203E-08 | -7.2029E-10 |
| 12 | 3.6005E-09 | -3.2364E-11 |
| 13 | 8.4487E-10 | -6.5686E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.945 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.0 deg | 5.264 | mm | 0.105 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.03242): the ray calculation breaks down at the outermost
  field (extreme asphere zone); up to 38 deg the heights agree with IH 5.264.
