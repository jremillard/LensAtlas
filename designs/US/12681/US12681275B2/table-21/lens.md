# Wide-angle lens, 6 elements, 2.667 mm, f/2.4

- lens: US12681275B2/table-21
- source: US12681275B2
- example: Table 21, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.667
- f_number: 2.4
- half_field_deg: 79.28
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 10 aspheric surfaces. The focal length is 2.667 mm at f/2.4, with a half field of 79.28
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.923 behind surface 1, as printed in the patent.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 79.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.267 | 0.499 | 1.6936 / 49.23 | element 1 |
| 2 | 2.530 | 2.578 | air |  |
| 3 | -2.114 | 0.872 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -8.377 | 0.104 | air | asphere |
| 5 | 5.467 | 1.077 | 1.8017 / 40.63 | element 3, asphere |
| 6 | -7.092 | 1.383 | air | asphere |
| 7 | 5.484 | 1.873 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.324 | 0.143 | air | asphere |
| 9 | -3.256 | 0.815 | 1.6700 / 19.39 | element 5, asphere |
| 10 | 24.251 | 2.209 | air | asphere |
| 11 | 4.052 | 1.948 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 29.490 | 0.279 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.773 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.32772 | 1.4068E-02 | -1.1487E-02 | 5.6085E-03 | -1.4195E-03 | 1.5116E-04 | 2.6467E-05 | -1.371E-05 | 2.2226E-06 | -1.3291E-07 |
| 4 | -108.276 | 4.6253E-02 | -8.6102E-02 | 9.1327E-02 | -6.3908E-02 | 3.1158E-02 | -1.0248E-02 | 2.1587E-03 | -2.6393E-04 | 1.4263E-05 |
| 5 | -4.27114 | 5.0811E-02 | -8.2152E-02 | 9.3126E-02 | -7.156E-02 | 3.8128E-02 | -1.3619E-02 | 3.1029E-03 | -4.0801E-04 | 2.3542E-05 |
| 6 | -17.9224 | 1.071E-02 | -3.5254E-03 | 3.919E-03 | -4.5328E-03 | 4.2904E-03 | -2.5646E-03 | 9.3215E-04 | -1.8882E-04 | 1.621E-05 |
| 7 | -6.74372 | 1.6314E-02 | -2.7305E-03 | -3.3994E-03 | 5.6994E-03 | -5.3939E-03 | 2.5428E-03 | -5.8812E-04 | 3.8309E-05 | 4.0344E-06 |
| 8 | -5.20239 | -1.2832E-01 | 1.7733E-01 | -1.7914E-01 | 1.2048E-01 | -5.4534E-02 | 1.6117E-02 | -2.9314E-03 | 2.9053E-04 | -1.1511E-05 |
| 9 | 0.226653 | -1.626E-01 | 2.3117E-01 | -2.2471E-01 | 1.5617E-01 | -7.5081E-02 | 2.4245E-02 | -4.9865E-03 | 5.8884E-04 | -3.0328E-05 |
| 10 | -90.3576 | -7.6617E-02 | 7.0281E-02 | -4.8455E-02 | 2.6881E-02 | -1.0572E-02 | 2.8167E-03 | -4.8027E-04 | 4.7187E-05 | -2.0324E-06 |
| 11 | -3.15808 | -1.3311E-02 | 3.0668E-03 | -9.0861E-04 | 2.0598E-04 | -3.0241E-05 | 2.8252E-06 | -1.6149E-07 | 5.1466E-09 | -7.0082E-11 |
| 12 | 33.8016 | -1.2047E-02 | 3.332E-03 | -1.1177E-03 | 2.3609E-04 | -3.0409E-05 | 2.4376E-06 | -1.1877E-07 | 3.219E-09 | -3.6713E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.667 | mm | 0.0107 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent puts a flat cover glass in front of the lens, 1 mm thick with a space of 0.5 mm behind
  it. It is left out here; for an object at infinity it changes nothing but the size of the front.
