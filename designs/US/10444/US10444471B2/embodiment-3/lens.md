# Miniature camera lens, 7 elements, 3.85 mm, f/1.35

- lens: US10444471B2/embodiment-3
- source: US10444471B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 1.35
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 3.85 mm at f/1.35, with a half field of 41.9 degrees.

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
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.583 | air | stop |
| 2 | 2.049 | 0.699 | 1.545 / 56 | element 1, asphere |
| 3 | 5.58 | 0.05 | air | asphere |
| 4 | 2.882 | 0.21 | 1.614 / 26 | element 2, asphere |
| 5 | 2.581 | 0.453 | air | asphere |
| 6 | 9.261 | 0.212 | 1.669 / 19.5 | element 3, asphere |
| 7 | 3.607 | 0.031 | air | asphere |
| 8 | 5.559 | 0.645 | 1.544 / 56 | element 4, asphere |
| 9 | -5.112 | 0.494 | air | asphere |
| 10 | -4.695 | 0.247 | 1.582 / 30.2 | element 5, asphere |
| 11 | -2.14 | 0.021 | air | asphere |
| 12 | 200 | 0.696 | 1.642 / 22.5 | element 6, asphere |
| 13 | 22.262 | 0.646 | air | asphere |
| 14 | 7.431 | 0.343 | 1.582 / 30.2 | element 7, asphere |
| 15 | 1.466 | 0.35 | air | asphere |
| 16 | infinity | 0.08 | 1.517 / 64.2 |  |
| 17 | infinity | 0.075 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.30581 | -8.6911E-04 | -9.6831E-03 | 2.0793E-02 | -2.2514E-02 | 1.2653E-02 | -3.3261E-03 | 2.9963E-04 |
| 3 | -89.967 | -9.4735E-02 | 2.004E-01 | -1.9109E-01 | 9.761E-02 | -1.8309E-02 | -4.0661E-03 | 1.6598E-03 |
| 4 | -17.945 | -1.4072E-01 | 2.5309E-01 | -2.094E-01 | 8.775E-02 | -5.0219E-03 | -1.0654E-02 | 3.1285E-03 |
| 5 | -10.571 | -1.2478E-02 | -1.4326E-02 | 1.4108E-01 | -1.9071E-01 | 1.0011E-01 | -1.2727E-02 | -4.5458E-03 |
| 6 | -60.311 | -1.3906E-01 | 8.0068E-02 | -1.1697E-01 | 9.3628E-02 | -4.1704E-02 | 5.813E-03 | 0 |
| 7 | -45.124 | -7.9871E-02 | 8.1382E-02 | -1.1291E-01 | 6.5586E-02 | -1.2374E-02 | 0 | 0 |
| 8 | -76.239 | -4.3581E-02 | 1.0314E-01 | -1.2775E-01 | 6.2996E-02 | -9.949E-03 | 0 | 0 |
| 9 | -51.488 | -1.0906E-01 | 6.4584E-02 | -6.7149E-02 | 5.1154E-02 | -2.492E-02 | 5.4448E-03 | 0 |
| 10 | 5.3301 | -2.2086E-01 | 2.2497E-01 | -1.9005E-01 | 1.1218E-01 | -3.2196E-02 | 3.4073E-03 | 0 |
| 11 | -1.0003 | -7.0282E-02 | 6.6057E-02 | -8.2504E-02 | 7.2161E-02 | -2.7345E-02 | 4.5134E-03 | -2.6595E-04 |
| 12 | 90 | 1.1822E-01 | -1.4517E-01 | 7.5047E-02 | -2.2009E-02 | 3.057E-03 | -1.5422E-04 | 0 |
| 13 | 89.996 | 5.6715E-02 | -5.5602E-02 | 1.0734E-02 | 2.4406E-03 | -1.9178E-03 | 3.9658E-04 | -2.7408E-05 |
| 14 | -29.821 | -2.5432E-01 | 1.9065E-01 | -1.074E-01 | 3.3984E-02 | -5.7295E-03 | 4.8978E-04 | -1.6816E-05 |
| 15 | -6.6546 | -1.1058E-01 | 6.6752E-02 | -2.6449E-02 | 5.9537E-03 | -7.3811E-04 | 4.7009E-05 | -1.2022E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.56 | mm | 0.0445 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -54.91 | mm | 0.439 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.97 | mm | 0.0718 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.52 | mm | 0.0522 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -39.1 | mm | 0.313 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
