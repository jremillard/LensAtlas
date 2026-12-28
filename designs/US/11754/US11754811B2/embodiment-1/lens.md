# Miniature camera lens, 8 elements, 9.178 mm, f/2.2

- lens: US11754811B2/embodiment-1
- source: US11754811B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.178
- f_number: 2.2
- half_field_deg: 22.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 9.178 mm at f/2.2, with a
half field of 22.76 degrees.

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
- Half field: 22.76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop in the patent, stop |
| 2 | 3.3 | 0.946 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -223.243 | 0.24 | air | 2 in the patent, asphere |
| 4 | -21.229 | 0.216 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | -12.392 | 0.03 | air | 4 in the patent, asphere |
| 6 | 10.083 | 0.448 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 3.418 | 1.327 | air | 6 in the patent, asphere |
| 8 | 7.753 | 0.284 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 8.985 | 0.798 | air | 8 in the patent, asphere |
| 10 | 8.896 | 0.646 | 1.5346 / 55.7 | 9 in the patent, element 5, asphere |
| 11 | 28.762 | 1.118 | air | 10 in the patent, asphere |
| 12 | -92.46 | 0.625 | 1.5844 / 28.22 | 11 in the patent, element 6, asphere |
| 13 | -18.373 | 0.318 | air | 12 in the patent, asphere |
| 14 | 4.079 | 0.448 | 1.5346 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 2.29 | 0.638 | air | 14 in the patent, asphere |
| 16 | -6.821 | 0.4 | 1.5346 / 55.7 | 15 in the patent, element 8, asphere |
| 17 | -12.17 | 0.62 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.296 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19203 | 5.7496E-04 | 4.6516E-06 | -1.7326E-06 | 2.3835E-06 | -6.1208E-07 | 5.802E-08 | -2.6073E-09 |
| 3 | -146.25 | 8.3184E-04 | 2.8376E-04 | -1.1349E-04 | 2.0275E-05 | -2.2439E-06 | 1.5505E-07 | -6.4232E-09 |
| 4 | 82.395 | -7.6861E-03 | 4.57E-03 | -1.6842E-03 | 2.5442E-04 | 1.8251E-05 | -9.8731E-06 | 8.6341E-07 |
| 5 | -77.611 | -6.8217E-04 | -1.1254E-03 | 3.0953E-04 | -2.9897E-04 | 1.6045E-04 | -3.9823E-05 | 4.7112E-06 |
| 6 | -6.7887 | 7.1919E-03 | -2.7917E-03 | 5.8612E-04 | 5.3984E-06 | -9.5697E-06 | -1.1727E-06 | 2.6829E-07 |
| 7 | -2.0279 | -8.0538E-04 | 5.1038E-03 | -2.1081E-03 | 9.7854E-04 | -3.1792E-04 | 7.3785E-05 | -9.4277E-06 |
| 8 | 3.5509 | -1.6205E-02 | 1.7489E-03 | 4.4392E-05 | -1.1153E-04 | 5.8002E-05 | -5.7139E-06 | -2.618E-07 |
| 9 | -18.561 | -1.6062E-02 | 1.9673E-03 | 2.2649E-04 | -3.7925E-04 | 2.4277E-04 | -8.1423E-05 | 1.7882E-05 |
| 10 | -0.47335 | -1.3563E-02 | 3.9892E-04 | 4.5584E-04 | -1.9658E-04 | 4.0061E-05 | -2.9973E-06 | -5.7588E-09 |
| 11 | -90 | -1.4694E-02 | -9.2971E-04 | 1.0246E-03 | -4.3148E-04 | 1.0284E-04 | -1.5896E-05 | 1.5679E-06 |
| 12 | -98.99 | -1.0521E-03 | -1.2306E-02 | 5.3593E-03 | -1.9838E-03 | 5.2802E-04 | -9.5485E-05 | 9.7482E-06 |
| 13 | 33.839 | -1.698E-03 | -9.6131E-03 | 3.7437E-03 | -9.2822E-04 | 1.7014E-04 | -2.7237E-05 | 3.5845E-06 |
| 14 | -18.285 | -6.8387E-02 | 8.5046E-03 | -3.9316E-03 | 2.7672E-03 | -9.8699E-04 | 1.9503E-04 | -2.2004E-05 |
| 15 | -8.1132 | -3.3601E-02 | 7.5476E-04 | 2.536E-03 | -1.1039E-03 | 2.2616E-04 | -2.611E-05 | 1.748E-06 |
| 16 | 2.4243 | -2.162E-02 | 2.241E-02 | -8.1084E-03 | 1.6152E-03 | -2.1652E-04 | 2.0645E-05 | -1.3143E-06 |
| 17 | 9.0268 | -2.473E-02 | 1.4544E-02 | -4.0087E-03 | 6.6164E-04 | -7.1994E-05 | 5.2266E-06 | -2.4253E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.6562E-11 | -4.7842E-13 |
| 3 | 1.4493E-10 | -1.3623E-12 |
| 4 | 0 | 0 |
| 5 | -2.176E-07 | 0 |
| 6 | 0 | 0 |
| 7 | 4.8893E-08 | 8.7508E-08 |
| 8 | 0 | 0 |
| 9 | -2.265E-06 | 1.1319E-07 |
| 10 | 0 | 0 |
| 11 | -7.8046E-08 | 0 |
| 12 | -3.9681E-07 | 0 |
| 13 | -3.0296E-07 | 1.1601E-08 |
| 14 | 1.3106E-06 | -3.1526E-08 |
| 15 | -6.3502E-08 | 9.6944E-10 |
| 16 | 4.8462E-08 | -7.6538E-10 |
| 17 | 6.4654E-09 | -7.5007E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.178 | mm | 0.0367 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.76 deg | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
