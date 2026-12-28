# Miniature camera lens, 7 elements, 5.46 mm, f/1.72

- lens: US10838173B2/embodiment-1
- source: US10838173B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: 1.72
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 5.46 mm at f/1.72, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.531 | air |  |
| 2 | 2.732 | 0.772 | 1.545 / 56 | element 1, asphere |
| 3 | 11.342 | 0.142 | air | asphere |
| 4 | infinity | -0.025 | air | stop |
| 5 | 4.83 | 0.23 | 1.671 / 19.5 | element 2, asphere |
| 6 | 3.196 | 0.287 | air | asphere |
| 7 | 7.725 | 0.56 | 1.544 / 55.9 | element 3, asphere |
| 8 | 103.478 | 0.425 | air | asphere |
| 9 | -39.943 | 0.767 | 1.639 / 23.5 | element 4, asphere |
| 10 | -36.127 | 0.303 | air | asphere |
| 11 | -3.759 | 0.591 | 1.544 / 55.9 | element 5, asphere |
| 12 | -1.854 | 0.05 | air | asphere |
| 13 | 5.142 | 0.529 | 1.681 / 18.7 | element 6, asphere |
| 14 | 3.263 | 0.944 | air | asphere |
| 15 | 4.735 | 0.36 | 1.535 / 55.8 | element 7, asphere |
| 16 | 1.795 | 0.5 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.030113 | -5.3978E-04 | -3.0328E-04 | -1.3271E-03 | 3.2016E-03 | -3.8378E-03 | 2.4197E-03 | -8.5832E-04 |
| 3 | -46.218 | -2.707E-02 | 3.1436E-02 | -2.78E-02 | 1.3481E-02 | -1.6864E-03 | -2.1084E-03 | 1.3535E-03 |
| 5 | -90 | 1.7804E-02 | -9.2522E-02 | 1.8533E-01 | -2.4662E-01 | 2.1688E-01 | -1.2313E-01 | 4.3414E-02 |
| 6 | -25.753 | 3.4249E-02 | -7.1974E-02 | 1.0733E-01 | -1.2048E-01 | 8.4836E-02 | -3.1622E-02 | 3.35E-03 |
| 7 | -21.44 | -1.8868E-02 | 3.0101E-02 | -1.0974E-01 | 2.0662E-01 | -2.5025E-01 | 1.9019E-01 | -8.72E-02 |
| 8 | -90 | -2.7132E-02 | -1.1859E-03 | -6.5399E-03 | 1.0989E-02 | -1.6128E-02 | 1.4207E-02 | -6.8672E-03 |
| 9 | 90 | -4.5124E-02 | 4.8001E-03 | -2.1044E-03 | -2.8103E-02 | 5.1834E-02 | -4.6609E-02 | 2.356E-02 |
| 10 | 89.503 | -3.9298E-02 | 2.627E-03 | 2.0546E-02 | -3.5301E-02 | 2.5774E-02 | -1.0734E-02 | 2.7341E-03 |
| 11 | 0.33419 | -2.1363E-02 | 2.1403E-02 | 1.3604E-02 | -2.6587E-02 | 1.2459E-02 | -1.2561E-03 | -6.6568E-04 |
| 12 | -1.2939 | 1.2635E-02 | -8.614E-03 | 1.1879E-02 | -7.8164E-03 | 1.4145E-03 | 7.2744E-04 | -3.8422E-04 |
| 13 | -2.7531 | -1.8667E-02 | -1.0177E-02 | 5.5276E-03 | -3.9003E-03 | 1.8581E-03 | -4.9793E-04 | 6.7088E-05 |
| 14 | -5.9372 | -2.9216E-02 | 7.6262E-03 | -5.6132E-03 | 2.5021E-03 | -6.5088E-04 | 1.0372E-04 | -1.0058E-05 |
| 15 | -50.499 | -1.2663E-01 | 5.1234E-02 | -1.9332E-02 | 5.6231E-03 | -1.0469E-03 | 1.2048E-04 | -8.3461E-06 |
| 16 | -7.6533 | -6.9496E-02 | 2.6276E-02 | -8.4222E-03 | 1.9162E-03 | -2.8868E-04 | 2.7936E-05 | -1.6592E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.581E-04 | -1.1853E-05 |
| 3 | -3.3921E-04 | 3.2332E-05 |
| 5 | -8.6171E-03 | 7.3347E-04 |
| 6 | 1.4127E-03 | -3.5176E-04 |
| 7 | 2.2153E-02 | -2.3975E-03 |
| 8 | 1.7368E-03 | -1.8617E-04 |
| 9 | -6.3629E-03 | 7.0883E-04 |
| 10 | -4.1042E-04 | 2.836E-05 |
| 11 | 2.0609E-04 | -1.7139E-05 |
| 12 | 6.5205E-05 | -3.8425E-06 |
| 13 | -3.6095E-06 | 2.2197E-08 |
| 14 | 5.5114E-07 | -1.3235E-08 |
| 15 | 3.2037E-07 | -5.2525E-09 |
| 16 | 5.4511E-08 | -7.4822E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.41 | mm | 0.0513 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.92 | mm | 0.119 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.32 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 549.1 | mm | 4.39 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.07 | mm | 0.0486 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.81 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.65 | mm | 0.0452 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
