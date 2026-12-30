# Wide-angle lens, 6 elements, 2.751 mm, f/2.4

- lens: US12681275B2/table-13
- source: US12681275B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.751
- f_number: 2.4
- half_field_deg: 79.82
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 10 aspheric surfaces. The focal length is 2.751 mm at f/2.4, with a half field of 79.82
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.145 behind surface 1, as printed in the patent.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 79.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.090 | 0.865 | 1.6936 / 49.23 | element 1 |
| 2 | 2.768 | 2.106 | air |  |
| 3 | -2.006 | 0.637 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -5.676 | 0.09 | air | asphere |
| 5 | 5.497 | 0.861 | 2.0655 / 50.93 | element 3, asphere |
| 6 | -7.248 | 1.37 | air | asphere |
| 7 | 6.460 | 1.699 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.383 | 0.14 | air | asphere |
| 9 | -3.114 | 0.839 | 1.6700 / 19.39 | element 5, asphere |
| 10 | 23.890 | 1.699 | air | asphere |
| 11 | 4.160 | 1.677 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 17.223 | 0.215 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.108 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.33652 | 1.2737E-02 | -1.1042E-02 | 5.5287E-03 | -1.379E-03 | 1.3435E-04 | 3.2058E-05 | -1.5016E-05 | 2.2968E-06 | -1.3191E-07 |
| 4 | -102.794 | 4.4226E-02 | -8.5765E-02 | 9.115E-02 | -6.3991E-02 | 3.1153E-02 | -1.0235E-02 | 2.1595E-03 | -2.6543E-04 | 1.4449E-05 |
| 5 | -3.90441 | 5.2856E-02 | -8.2926E-02 | 9.3047E-02 | -7.1573E-02 | 3.8158E-02 | -1.3622E-02 | 3.1074E-03 | -4.0819E-04 | 2.3452E-05 |
| 6 | -15.226 | 1.2309E-02 | -5.0366E-03 | 4.6889E-03 | -4.8056E-03 | 4.4969E-03 | -2.6065E-03 | 9.286E-04 | -1.8464E-04 | 1.5992E-05 |
| 7 | -10.4482 | 1.9601E-02 | -3.2521E-03 | -3.097E-03 | 5.5907E-03 | -5.4554E-03 | 2.5607E-03 | -5.5473E-04 | 3.4939E-05 | -2.8161E-07 |
| 8 | -4.35385 | -1.2606E-01 | 1.7782E-01 | -1.7952E-01 | 1.2057E-01 | -5.4552E-02 | 1.6127E-02 | -2.9322E-03 | 2.8931E-04 | -1.1536E-05 |
| 9 | 0.406046 | -1.6491E-01 | 2.3091E-01 | -2.244E-01 | 1.561E-01 | -7.5072E-02 | 2.4237E-02 | -4.9849E-03 | 5.8907E-04 | -3.0559E-05 |
| 10 | 92.0392 | -7.5169E-02 | 7.0541E-02 | -4.8649E-02 | 2.6988E-02 | -1.0579E-02 | 2.8106E-03 | -4.8064E-04 | 4.7596E-05 | -2.078E-06 |
| 11 | -6.00462 | -1.4001E-02 | 2.9792E-03 | -9.1053E-04 | 2.0577E-04 | -3.0295E-05 | 2.8236E-06 | -1.6148E-07 | 5.1672E-09 | -7.0021E-11 |
| 12 | -69.3324 | -1.5094E-02 | 3.3439E-03 | -1.1209E-03 | 2.3562E-04 | -3.0408E-05 | 2.4343E-06 | -1.1857E-07 | 3.2037E-09 | -3.6901E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.751 | mm | 0.011 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent puts a flat cover glass in front of the lens, 1 mm thick with a space of 0.5 mm behind
  it. It is left out here; for an object at infinity it changes nothing but the size of the front.
