# Wide-angle lens, 7 elements, 2.1569 mm

- lens: US12443010B2/table-19
- source: US12443010B2
- example: Table 19, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1569
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly
and imaging device including seven lenses of −−−++−+ or −−−+−++ refractive powers". It has 7
elements and 9 aspheric surfaces. The focal length is 2.1569 mm, with a half field of 98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.6528 | 1.3 | 1.78 / 49.61 | element 1 |
| 2 | 5.8229 | 3.1638 | air |  |
| 3 | 19.88 | 0.67 | 1.52 / 56.98 | element 2, asphere |
| 4 | 2.4565 | 3.1552 | air | asphere |
| 5 | -5.2358 | 1.24 | 1.54 / 56.11 | element 3, asphere |
| 6 | -10.2055 | 0.1448 | air | asphere |
| 7 | 9.3800 | 2.6 | 1.85 / 23.79 | element 4 |
| 8 | -9.3800 | -0.1024 | air |  |
| 9 | infinity | 0.2 | air | stop |
| 10 | 9.7229 | 2.52 | 1.64 / 23.53 | element 5, asphere |
| 11 | 1.2856 | 3.17 | 1.54 / 56.11 | element 6, asphere |
| 12 | -8.5820 | 0.2721 | air | asphere |
| 13 | 9.3000 | 2 | 1.54 / 56.11 | element 7, asphere |
| 14 | -10.2313 | 1.0026 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 1.9962 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.21 | filter or cover glass |
| 18 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -120 | 9.0719E-04 | -1.9002E-05 | 7.5092E-07 | -2.7227E-08 | 6.5158E-10 |
| 4 | -1.3386 | 5.9715E-03 | 3.785E-04 | 2.2685E-06 | 3.3608E-07 | 3.0604E-07 |
| 5 | 2.2546 | -5.54E-03 | 4.1069E-04 | 1.6756E-05 | -2.9208E-06 | 1.0887E-06 |
| 6 | 5.4197 | -7.0322E-03 | 6.3452E-04 | -3.9466E-05 | 5.9219E-06 | -1.0475E-07 |
| 10 | -20.7513 | -4.0939E-03 | 3.0297E-04 | -7.4436E-05 | 4.6143E-05 | -1.0335E-05 |
| 11 | -1 | -2.1695E-04 | 1.8742E-03 | -4.732E-04 | 6.9285E-05 | -4.1979E-06 |
| 12 | -26.3752 | -6.3853E-03 | 6.5068E-04 | -3.7999E-05 | 3.283E-06 | -1.7631E-07 |
| 13 | -16.8919 | -1.3623E-03 | 2.2548E-05 | 4.2354E-06 | 3.4189E-07 | -1.5655E-08 |
| 14 | 0 | -9.435E-04 | -5.0312E-05 | 5.2635E-06 | -5.8811E-07 | 3.6735E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1569 | mm | 0.0299 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21, 1.535 for 1.54 /
  56.11, 1.639 for 1.64 / 23.53 the focal length is 2.164 mm and the rays meet; with the printed
  ones it is 2.128 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
