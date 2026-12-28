# Miniature camera lens, 6 elements, 7.892 mm, f/2

- lens: US11774726B2/embodiment-1
- source: US11774726B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.892
- f_number: 2
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 7.892 mm at f/2, with a half
field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.082 | air | stop in the patent, stop |
| 2 | 2.197 | 1.375 | 1.5267 / 76.6 | 1 in the patent, element 1, asphere |
| 3 | -61.236 | 0.173 | air | 2 in the patent, asphere |
| 4 | 18.237 | 0.35 | 1.5661 / 37.71 | 3 in the patent, element 2, asphere |
| 5 | 7.812 | 0.354 | air | 4 in the patent, asphere |
| 6 | -4.545 | 0.35 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 27.488 | 0.355 | air | 6 in the patent, asphere |
| 8 | 8.692 | 0.35 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 14.552 | 1.715 | air | 8 in the patent, asphere |
| 10 | 13.15 | 0.35 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 4.311 | 0.164 | air | 10 in the patent, asphere |
| 12 | -399.766 | 0.924 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | 1998.828 | 0.25 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.57 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.3824E-03 | -4.3037E-05 | -5.9113E-04 | 6.3428E-04 | -4.6174E-04 | 1.8475E-04 | -4.3677E-05 |
| 3 | -82.275 | 2.5553E-02 | -1.1368E-02 | 3.4591E-03 | -9.2105E-04 | 1.8015E-04 | -2.1438E-05 | 1.4414E-06 |
| 4 | 98.772 | 3.0214E-02 | -1.3468E-02 | 8.1355E-03 | -6.1065E-03 | 4.9426E-03 | -2.6489E-03 | 8.3916E-04 |
| 5 | 6.2008 | -1.203E-03 | 8.4432E-03 | 1.7108E-02 | -3.7157E-02 | 4.3949E-02 | -2.8529E-02 | 9.5704E-03 |
| 6 | 7.2963 | 1.7335E-02 | 9.1448E-02 | -1.1679E-01 | 1.1127E-01 | -7.8477E-02 | 3.8089E-02 | -1.1483E-02 |
| 7 | -79.723 | -2.6113E-02 | 1.2752E-01 | -1.6961E-01 | 1.8511E-01 | -1.6929E-01 | 1.0991E-01 | -4.5289E-02 |
| 8 | 31.201 | -1.4171E-01 | 4.1188E-02 | -5.2585E-03 | -4.6289E-02 | 7.4809E-02 | -7.1839E-02 | 4.3567E-02 |
| 9 | 60.407 | -8.6024E-02 | 1.0792E-02 | 3.7385E-02 | -7.5941E-02 | 8.0556E-02 | -5.0884E-02 | 1.9087E-02 |
| 10 | -31.211 | -4.6344E-02 | -1.4698E-02 | 1.0627E-02 | -2.0874E-03 | 6.7628E-05 | 3.6076E-05 | -5.9427E-06 |
| 11 | 0.084386 | -3.4928E-02 | -1.5135E-02 | 1.1961E-02 | -4.3086E-03 | 9.2589E-04 | -1.2172E-04 | 9.4443E-06 |
| 12 | -99 | -1.5376E-02 | 8.343E-03 | -2.7719E-03 | 3.7979E-04 | -2.5947E-05 | 9.8146E-07 | -2.101E-08 |
| 13 | 99 | -3.2157E-02 | 6.8847E-03 | 2.0883E-04 | -4.7848E-04 | 1.021E-04 | -1.0021E-05 | 4.2509E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.4201E-06 | -3.1431E-07 |
| 3 | -5.0423E-08 | 7.1542E-10 |
| 4 | -1.3722E-04 | 8.8778E-06 |
| 5 | -1.198E-03 | -5.3831E-05 |
| 6 | 1.8495E-03 | -1.1794E-04 |
| 7 | 1.0175E-02 | -9.2742E-04 |
| 8 | -1.5575E-02 | 2.4317E-03 |
| 9 | -3.8181E-03 | 3.0835E-04 |
| 10 | 3.724E-07 | -8.5853E-09 |
| 11 | -3.925E-07 | 6.6942E-09 |
| 12 | 2.392E-10 | -1.1291E-12 |
| 13 | 5.2384E-10 | -4.0749E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.892 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.5 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
