# Miniature camera lens, 6 elements, 6 mm

- lens: US11644649B2/table-32
- source: US11644649B2
- example: Table 32, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6878 | 0.8193 | 1.55 / 56.1 | element 1, asphere |
| 2 | 192.5594 | 0.03 | air | asphere |
| 3 | 6.4868 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1845 | 0.2832 | air | asphere |
| 5 | infinity | 0.0808 | air | stop |
| 6 | 2.2754 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 7 | 2.1418 | 0.4672 | air | asphere |
| 8 | -13.4480 | 0.3233 | 1.65 / 23.5 | element 4, asphere |
| 9 | -4.7350 | 0.8472 | air | asphere |
| 10 | -2.5486 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 11 | -3.3962 | 0.8254 | air | asphere |
| 12 | -2.8460 | 0.1409 | 1.55 / 56.1 | element 6, asphere |
| 13 | -18.0095 | 0.4312 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.4314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0512 | -2.5364E-03 | -3.9364E-03 | 2.7345E-03 | 3.4934E-03 | -1.0852E-02 | 7.1167E-03 | -1.6038E-03 |
| 2 | 99 | -3.0673E-02 | 1.5615E-01 | -3.4769E-01 | 4.2602E-01 | -2.8387E-01 | 9.7024E-02 | -1.3437E-02 |
| 3 | 12.4067 | -7.3737E-02 | 2.2191E-01 | -4.466E-01 | 5.7742E-01 | -3.8852E-01 | 1.1992E-01 | -1.1886E-02 |
| 4 | 0.7119 | -5.333E-02 | 1.5281E-01 | -2.6685E-01 | 5.4802E-01 | -5.2024E-01 | 2.7559E-01 | -7.9626E-02 |
| 6 | -0.0425 | -8.3879E-02 | 6.2344E-02 | 1.3916E-01 | -4.6385E-02 | 1.0865E-01 | -1.9213E-01 | 9.1885E-02 |
| 7 | 0.3484 | -8.7916E-02 | 2.9547E-02 | 3.0122E-01 | -5.5438E-01 | 1.0126E+00 | -9.774E-01 | 3.7745E-01 |
| 8 | -4.9183 | -3.6339E-02 | -2.3364E-02 | 1.1298E-02 | 3.573E-02 | 1.2758E-02 | -7.6196E-02 | 4.4473E-02 |
| 9 | 5.1373 | -2.6493E-02 | -3.2959E-02 | 2.2748E-02 | -6.3558E-02 | 1.6227E-01 | -1.7478E-01 | 6.8525E-02 |
| 10 | 3.0765 | 6.304E-02 | -2.8189E-01 | 2.2608E-01 | -1.0131E-01 | -6.7945E-02 | 1.2036E-01 | -3.6456E-02 |
| 11 | 1.3869 | 1.1219E-01 | -2.5843E-01 | 2.3914E-01 | -1.7643E-01 | 1.0039E-01 | -2.9222E-02 | 2.9479E-03 |
| 12 | -0.5361 | -1.0485E-02 | 3.5481E-02 | -4.2913E-02 | 2.7575E-02 | -8.914E-03 | 1.4562E-03 | -9.755E-05 |
| 13 | -120 | -8.2981E-02 | 6.0861E-02 | -4.7029E-02 | 2.4342E-02 | -7.2754E-03 | 1.1665E-03 | -7.7903E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.122 | printed | TABLE-US-00032 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.62 | mm | 0.0262 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.994 mm and the rays meet; with
  the printed ones it is 5.889 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
