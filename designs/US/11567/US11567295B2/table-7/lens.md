# Wide-angle lens, 7 elements, 2.41 mm, f/2.4

- lens: US11567295B2/table-7
- source: US11567295B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.41
- f_number: 2.4
- half_field_deg: 80.47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The focal length is 2.41 mm at f/2.4, with a
half field of 80.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 80.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.4746 | 0.9882 | 1.78 / 49.61 | element 1 |
| 2 | 3.5898 | 1.8766 | air |  |
| 3 | -3.6288 | 1.6 | 1.60 / 40.10 | element 2, asphere |
| 4 | -8.4162 | 0.3407 | air | asphere |
| 5 | 13.6298 | 1.6598 | 1.55 / 56.11 | element 3, asphere |
| 6 | -3.2780 | 0.262 | air | asphere |
| 7 | infinity | 0.03 | air | stop |
| 8 | 4.6531 | 2.4508 | 1.76 / 52.33 | element 4 |
| 9 | -4.4767 | 0.0478 | air |  |
| 10 | -5.4305 | 0.4 | 1.67 / 20.37 | element 5, asphere |
| 11 | 3.4448 | 0.1139 | air | asphere |
| 12 | 2.8587 | 0.5081 | 1.55 / 56.11 | element 6, asphere |
| 13 | 7.9605 | 0.9212 | air | asphere |
| 14 | 3.5609 | 0.4 | 1.55 / 56.11 | element 7, asphere |
| 15 | 2.2510 | 0.1707 | air | asphere |
| 16 | infinity | 0.21 | 1.53 / 55.77 | filter or cover glass |
| 17 | infinity | 0.5398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.2298 | 1.5601E-03 | -1.3179E-03 | 9.2201E-04 | -2.1877E-04 | 2.0293E-05 | -1.5328E-07 | -6.5487E-08 |
| 4 | 18.0313 | 4.3375E-02 | -9.2028E-03 | 7.6069E-03 | -3.0326E-03 | 1.322E-03 | -4.4039E-04 | 6.049E-05 |
| 5 | 22.7045 | 2.3559E-02 | -1.7653E-02 | 1.2591E-02 | -5.3637E-03 | 1.0693E-03 | -1.0997E-04 | 1.0046E-05 |
| 6 | -0.2698 | -9.0003E-04 | -5.2128E-03 | 6.9304E-03 | -5.902E-03 | 2.7117E-03 | -6.3806E-04 | 6.1216E-05 |
| 10 | -9.461 | 2.8655E-02 | -6.7797E-02 | 6.5528E-02 | -3.8034E-02 | 1.2726E-02 | -2.3598E-03 | 2.0667E-04 |
| 11 | -9.7546 | 2.3602E-02 | 1.273E-02 | -3.3708E-02 | 2.8513E-02 | -1.2451E-02 | 2.7135E-03 | -2.3375E-04 |
| 12 | -6.4432 | -8.804E-02 | 1.5949E-01 | -1.3384E-01 | 7.0344E-02 | -2.3009E-02 | 4.2914E-03 | -3.582E-04 |
| 13 | 10.3776 | -8.6287E-02 | 9.1947E-02 | -3.7186E-02 | 6.2274E-03 | 9.267E-04 | -5.7445E-04 | 6.6301E-05 |
| 14 | -34.1497 | -7.3603E-02 | -1.2052E-02 | 2.7354E-02 | -1.2628E-02 | 2.7583E-03 | -2.8342E-04 | 1.0578E-05 |
| 15 | -9.6467 | -5.2205E-02 | 8.2597E-03 | 1.5755E-04 | -2.0585E-04 | -8.2693E-05 | 2.917E-05 | -2.2571E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.41 | mm | 0.0258 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.53 / 55.77, 1.546 for 1.55 /
  56.11, 1.667 for 1.67 / 20.37 the focal length is 2.404 mm and the rays meet; with the printed
  ones it is 2.39 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
