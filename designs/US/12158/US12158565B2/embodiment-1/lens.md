# Miniature camera lens, 7 elements, 6.704 mm, f/2.04

- lens: US12158565B2/embodiment-1
- source: US12158565B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.704
- f_number: 2.04
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.704 mm at f/2.04, with a half
field of 42.8 degrees.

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
- Half field: 42.795 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.578 | air | stop in the patent, stop |
| 2 | 2.544 | 0.805 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 8.84 | 0.333 | air | 2 in the patent, asphere |
| 4 | 19.581 | 0.35 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 6.741 | 0.302 | air | 4 in the patent, asphere |
| 6 | 18.215 | 0.832 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -11.283 | 0.208 | air | 6 in the patent, asphere |
| 8 | -7.426 | 0.36 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | -47.491 | 0.362 | air | 8 in the patent, asphere |
| 10 | 6.092 | 0.503 | 1.6153 / 25.94 | 9 in the patent, element 5, asphere |
| 11 | 35.667 | 0.935 | air | 10 in the patent, asphere |
| 12 | 5.183 | 0.665 | 1.6153 / 25.94 | 11 in the patent, element 6, asphere |
| 13 | 4.319 | 0.633 | air | 12 in the patent, asphere |
| 14 | -15.594 | 0.61 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 5.011 | 0.319 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.372 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.755E-04 | 2.4561E-03 | -6.2271E-03 | 9.0506E-03 | -8.007E-03 | 4.3628E-03 | -1.4542E-03 |
| 3 | 0 | -9.6932E-03 | 4.0134E-03 | -5.393E-03 | 4.7341E-03 | -2.4391E-03 | 6.3228E-04 | -6.2386E-05 |
| 4 | 0 | -2.7999E-02 | 1.0078E-02 | 5.3894E-03 | -9.2391E-03 | 7.7431E-03 | -3.9602E-03 | 1.2052E-03 |
| 5 | 0 | -2.462E-02 | 2.1452E-02 | -2.5181E-02 | 4.1357E-02 | -4.2408E-02 | 2.7179E-02 | -1.0585E-02 |
| 6 | 0 | -1.5747E-02 | 1.1122E-02 | -4.4628E-02 | 7.668E-02 | -7.9616E-02 | 5.0756E-02 | -1.9413E-02 |
| 7 | 0 | -8.9975E-03 | 1.2282E-02 | -3.274E-02 | 3.9967E-02 | -3.2092E-02 | 1.6465E-02 | -5.0607E-03 |
| 8 | 0 | -2.9046E-02 | 1.2797E-02 | -6.5192E-03 | 6.4101E-03 | -7.3483E-03 | 5.2421E-03 | -1.9412E-03 |
| 9 | 0 | -4.9077E-02 | 1.383E-02 | -4.1353E-03 | 1.8511E-03 | -1.0487E-03 | 5.2043E-04 | -1.3842E-04 |
| 10 | 0 | -1.808E-02 | -3.9099E-03 | -2.7964E-03 | 3.8859E-03 | -2.5463E-03 | 9.3172E-04 | -1.9464E-04 |
| 11 | 0 | 1.2272E-03 | -6.0186E-03 | 7.4212E-04 | 9.3612E-05 | -1.0328E-04 | 3.6813E-05 | -6.1553E-06 |
| 12 | -1 | -3.3261E-02 | -1.1193E-03 | -2.1428E-05 | 2.7591E-04 | -6.2072E-05 | 6.3502E-06 | -3.5107E-07 |
| 13 | 0 | -2.9471E-02 | -1.3347E-03 | 8.4149E-04 | -1.3107E-04 | 1.2014E-05 | -6.8702E-07 | 2.1171E-08 |
| 14 | 0 | -4.9541E-02 | 1.7439E-02 | -3.6105E-03 | 4.4289E-04 | -3.3166E-05 | 1.5461E-06 | -4.4024E-08 |
| 15 | -1 | -5.2381E-02 | 1.3658E-02 | -2.1607E-03 | 2.1423E-04 | -1.3878E-05 | 5.8753E-07 | -1.5631E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.7203E-04 | -2.2226E-05 |
| 3 | -1.9369E-06 | 0 |
| 4 | -1.9534E-04 | 1.2533E-05 |
| 5 | 2.2984E-03 | -2.125E-04 |
| 6 | 4.0801E-03 | -3.6234E-04 |
| 7 | 8.407E-04 | -5.8254E-05 |
| 8 | 3.5337E-04 | -2.5402E-05 |
| 9 | 1.7316E-05 | -8.1141E-07 |
| 10 | 2.1682E-05 | -9.8971E-07 |
| 11 | 4.8702E-07 | -1.4848E-08 |
| 12 | 1.027E-08 | -1.2606E-10 |
| 13 | -1.9304E-10 | -3.1505E-12 |
| 14 | 7.0332E-10 | -4.8439E-12 |
| 15 | 2.368E-10 | -1.557E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.704 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.795 deg | 6.247 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
