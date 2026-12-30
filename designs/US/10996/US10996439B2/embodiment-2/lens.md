# Wide-angle lens, 5 elements, f/1.2

- lens: US10996439B2/embodiment-2
- source: US10996439B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 1.2
- half_field_deg: 55.36
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly". It has
5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 2.159 mm,
with a half field of 55.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8009 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.3373 | 1.021 | 1.53 / 55.8 | element 1, asphere |
| 2 | -2.0289 | 0.1104 | air | asphere |
| 3 | 3.4698 | 0.6458 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.3824 | 1.343 | air | asphere |
| 5 | 11.9613 | 1.2676 | 1.53 / 55.8 | element 3, asphere |
| 6 | -4.6623 | 0.1583 | air | asphere |
| 7 | 3.3498 | 1.4003 | 1.53 / 55.8 | element 4, asphere |
| 8 | -6.3859 | 0.5733 | air | asphere |
| 9 | 1.8592 | 1.0404 | 1.53 / 55.8 | element 5, asphere |
| 10 | 1.8534 | 0.9387 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64.2 |  |
| 12 | infinity | 0.1103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.2837 | 1.3444E-02 | -2.1683E-03 | 2.6176E-04 | -2.0196E-05 | 9.4504E-07 | -2.4285E-08 | 2.6692E-10 |
| 2 | -14.5563 | 1.4391E-02 | -3.1393E-03 | 5.7988E-04 | -7.1213E-05 | 5.2216E-06 | -2.0165E-07 | 3.1301E-09 |
| 3 | 1.2441 | 3.3415E-02 | -6.8953E-02 | 5.2354E-02 | -2.3181E-02 | 5.9166E-03 | -8.1041E-04 | 4.575E-05 |
| 4 | 0.0156 | -1.4153E-01 | 2.4727E-01 | -4.6011E-01 | 6.1033E-01 | -4.9301E-01 | 2.1376E-01 | -3.7935E-02 |
| 5 | 3.9689 | -1.157E-03 | -5.7705E-03 | 3.3514E-03 | -1.5279E-03 | 4.023E-04 | -4.4255E-05 | 3.2768E-07 |
| 6 | 3.9839 | -4.2088E-02 | 1.4316E-02 | -6.5834E-03 | 1.8045E-03 | -2.6685E-04 | 7.5067E-06 | 1.7583E-06 |
| 7 | -6.1902 | -1.5253E-02 | 1.1563E-02 | -5.6169E-03 | 1.6007E-03 | -2.5882E-04 | 2.1654E-05 | -7.246E-07 |
| 8 | 0.8792 | -4.0492E-02 | 2.3683E-02 | -8.3671E-03 | 1.9269E-03 | -2.5104E-04 | 1.5829E-05 | -3.4332E-07 |
| 9 | -0.8903 | -7.6142E-02 | 1.551E-02 | -1.0099E-02 | 4.3318E-03 | -9.0325E-04 | 9.2739E-05 | -3.8153E-06 |
| 10 | -1.9598 | 8.3394E-03 | -3.1734E-02 | 1.5169E-02 | -4.1147E-03 | 6.6814E-04 | -5.8466E-05 | 2.0611E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1103 | mm | 0.043 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 2.18 | mm | 0.026 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.0 %
  short (2.159 instead of 2.18 mm).
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.159 mm follows from the table.
