# Wide-angle lens, 6 elements, 2.858 mm, f/2.399

- lens: US12681275B2/table-17
- source: US12681275B2
- example: Table 17, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.858
- f_number: 2.399
- half_field_deg: 76.115
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 10 aspheric surfaces. The focal length is 2.858 mm at f/2.399, with a half field of
76.115 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.866 behind surface 1, as printed in the patent.
- F-number 2.399 (focal length divided by entrance pupil diameter).
- Half field: 76.115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.724 | 0.625 | 1.6936 / 49.23 | element 1 |
| 2 | 2.554 | 2.663 | air |  |
| 3 | -2.078 | 0.755 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -6.349 | 0.091 | air | asphere |
| 5 | 5.386 | 1.034 | 1.8017 / 40.63 | element 3, asphere |
| 6 | -6.838 | 1.318 | air | asphere |
| 7 | 5.975 | 1.848 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.289 | 0.124 | air | asphere |
| 9 | -3.294 | 0.68 | 1.6700 / 19.39 | element 5, asphere |
| 10 | 30.994 | 2.684 | air | asphere |
| 11 | 4.519 | 1.831 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 10.545 | 0.245 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.38908 | 1.3077E-02 | -1.0987E-02 | 5.5695E-03 | -1.4012E-03 | 1.3441E-04 | 3.3215E-05 | -1.4743E-05 | 2.2259E-06 | -1.2382E-07 |
| 4 | -84.8371 | 4.3644E-02 | -8.4877E-02 | 9.1201E-02 | -6.4039E-02 | 3.1157E-02 | -1.0233E-02 | 2.1601E-03 | -2.6512E-04 | 1.4393E-05 |
| 5 | -2.55287 | 5.2637E-02 | -8.2553E-02 | 9.3093E-02 | -7.1602E-02 | 3.8141E-02 | -1.3627E-02 | 3.1063E-03 | -4.0818E-04 | 2.3535E-05 |
| 6 | -18.4881 | 1.2414E-02 | -3.6594E-03 | 4.0775E-03 | -4.8129E-03 | 4.4718E-03 | -2.6127E-03 | 9.2692E-04 | -1.8366E-04 | 1.5654E-05 |
| 7 | -5.12851 | 1.8676E-02 | -4.2992E-03 | -3.1099E-03 | 5.7462E-03 | -5.4059E-03 | 2.5251E-03 | -5.7374E-04 | 3.429E-05 | 4.7653E-06 |
| 8 | -4.51267 | -1.2456E-01 | 1.7786E-01 | -1.7947E-01 | 1.2056E-01 | -5.4564E-02 | 1.6129E-02 | -2.9321E-03 | 2.9012E-04 | -1.1433E-05 |
| 9 | 0.150779 | -1.6237E-01 | 2.3117E-01 | -2.2432E-01 | 1.5612E-01 | -7.5069E-02 | 2.4239E-02 | -4.9862E-03 | 5.8896E-04 | -3.036E-05 |
| 10 | 89.8769 | -7.5471E-02 | 7.059E-02 | -4.8671E-02 | 2.6994E-02 | -1.0577E-02 | 2.811E-03 | -4.8032E-04 | 4.757E-05 | -2.078E-06 |
| 11 | -1.31032 | -1.4959E-02 | 2.8684E-03 | -9.0556E-04 | 2.0585E-04 | -3.0295E-05 | 2.8249E-06 | -1.6136E-07 | 5.1579E-09 | -7.0068E-11 |
| 12 | 5.53473 | -1.6816E-02 | 3.4522E-03 | -1.1171E-03 | 2.3498E-04 | -3.0389E-05 | 2.4352E-06 | -1.1858E-07 | 3.2109E-09 | -3.6766E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.858 | mm | 0.0114 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent puts a flat cover glass in front of the lens, 1 mm thick with a space of 0.5 mm behind
  it. It is left out here; for an object at infinity it changes nothing but the size of the front.
