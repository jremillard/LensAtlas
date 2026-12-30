# Wide-angle lens, 6 elements, 3.514 mm, f/2.4

- lens: US12681275B2/table-5
- source: US12681275B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.514
- f_number: 2.4
- half_field_deg: 60.94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 10 aspheric surfaces. The focal length is 3.514 mm at f/2.4, with a half field of 60.94
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.948 behind surface 1, as printed in the patent.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 60.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.298 | 1.574 | 1.6936 / 49.23 | element 1 |
| 2 | 3.393 | 1.982 | air |  |
| 3 | -1.837 | 0.779 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -4.231 | 0.094 | air | asphere |
| 5 | 4.898 | 1.126 | 1.8017 / 40.63 | element 3, asphere |
| 6 | -7.684 | 0.985 | air | asphere |
| 7 | 6.557 | 1.693 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.712 | 0.201 | air | asphere |
| 9 | -3.171 | 1.093 | 1.6700 / 19.39 | element 5, asphere |
| 10 | 24.785 | 1.438 | air | asphere |
| 11 | 3.851 | 2.096 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 9.638 | 0.44 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.568 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.93217 | 1.4109E-02 | -1.178E-02 | 6.1443E-03 | -1.6431E-03 | 1.5857E-04 | 3.8996E-05 | -1.6151E-05 | 2.3115E-06 | -1.2433E-07 |
| 4 | -36.1432 | 4.4596E-02 | -8.4178E-02 | 9.0808E-02 | -6.4174E-02 | 3.1395E-02 | -1.032E-02 | 2.1484E-03 | -2.5539E-04 | 1.3246E-05 |
| 5 | -2.93907 | 4.745E-02 | -8.2506E-02 | 9.2813E-02 | -7.1563E-02 | 3.819E-02 | -1.3645E-02 | 3.1002E-03 | -4.0746E-04 | 2.3799E-05 |
| 6 | -16.6167 | 1.1635E-02 | -5.1408E-03 | 4.6681E-03 | -5.4564E-03 | 5.0793E-03 | -2.8617E-03 | 9.2994E-04 | -1.6491E-04 | 1.2504E-05 |
| 7 | -5.02245 | 1.986E-02 | -1.1572E-03 | -5.8302E-03 | 6.8269E-03 | -5.3174E-03 | 2.304E-03 | -5.0063E-04 | 3.5524E-05 | 2.364E-06 |
| 8 | -4.39471 | -1.2655E-01 | 1.7769E-01 | -1.7845E-01 | 1.2004E-01 | -5.437E-02 | 1.6041E-02 | -2.9088E-03 | 2.8879E-04 | -1.1525E-05 |
| 9 | -0.0867966 | -1.6428E-01 | 2.3032E-01 | -2.2296E-01 | 1.554E-01 | -7.5132E-02 | 2.4308E-02 | -4.9975E-03 | 5.9303E-04 | -3.1221E-05 |
| 10 | -25.4243 | -7.6834E-02 | 7.0538E-02 | -4.8772E-02 | 2.7019E-02 | -1.0576E-02 | 2.8164E-03 | -4.851E-04 | 4.8816E-05 | -2.1933E-06 |
| 11 | -8.66425 | -1.7308E-02 | 3.1286E-03 | -9.3326E-04 | 2.1302E-04 | -3.0784E-05 | 2.8096E-06 | -1.5788E-07 | 5.1623E-09 | -7.834E-11 |
| 12 | 5.71407 | -1.9033E-02 | 3.3386E-03 | -1.1277E-03 | 2.361E-04 | -3.0407E-05 | 2.4412E-06 | -1.1909E-07 | 3.1784E-09 | -3.4782E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.514 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent puts a flat cover glass in front of the lens, 1 mm thick with a space of 0.5 mm behind
  it. It is left out here; for an object at infinity it changes nothing but the size of the front.
