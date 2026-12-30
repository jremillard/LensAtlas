# Wide-angle lens, 7 elements, 2.255 mm

- lens: US12443010B2/table-16
- source: US12443010B2
- example: Table 16, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.255
- half_field_deg: 97
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly
and imaging device including seven lenses of −−−++−+ or −−−+−++ refractive powers". It has 7
elements and 9 aspheric surfaces. The focal length is 2.255 mm, with a half field of 97 degrees.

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
- Half field: 97 degrees.
- Image: surface 19, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3783 | 1.457 | 1.82 / 46.6 | element 1 |
| 2 | 5.7559 | 3.3385 | air |  |
| 3 | 24.1543 | 0.8742 | 1.54 / 56.1 | element 2, asphere |
| 4 | 2.6455 | 2.2693 | air | asphere |
| 5 | -4.8786 | 1.2289 | 1.54 / 56.1 | element 3, asphere |
| 6 | -137.3179 | 0.1011 | air | asphere |
| 7 | 5.5695 | 2.3029 | 1.92 / 20.9 | element 4 |
| 8 | 15.0000 | 0.1457 | air |  |
| 9 | infinity | 0.2173 | air | stop |
| 10 | 4.4565 | 3.0597 | 1.54 / 56.1 | element 5, asphere |
| 11 | -2.2998 | 0.8451 | 1.64 / 23.5 | element 6, asphere |
| 12 | 18.5610 | 0.6702 | air | asphere |
| 13 | 4.6118 | 3.458 | 1.59 / 61.2 | element 7, asphere |
| 14 | -5.5551 | 0.1457 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 1.8423 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 2.737513 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.9913E-04 | 8.4205E-06 | -3.7147E-07 | -3.5378E-08 | 1.4341E-09 |
| 4 | 0 | 3.3306E-04 | -1.4039E-04 | 5.5337E-05 | 3.5982E-06 | -6.1855E-17 |
| 5 | 0 | 4.7999E-04 | 2.5703E-04 | -5.0903E-06 | -2.3229E-06 | 1.4893E-07 |
| 6 | -100 | -1.8793E-03 | -2.6011E-05 | 6.4443E-05 | -1.19E-05 | 6.9342E-07 |
| 10 | 0 | -4.051E-03 | -3.0595E-06 | 2.1935E-04 | -5.4714E-05 | 4.9476E-06 |
| 11 | 0 | -1.8189E-02 | 7.6887E-04 | -1.4109E-04 | 1.4911E-04 | -1.3697E-05 |
| 12 | 0 | -9.6677E-03 | 1.6647E-03 | -1.9979E-04 | 1.7899E-05 | -1.0813E-06 |
| 13 | -7.3684 | -1.1782E-03 | 1.2124E-04 | -2.878E-05 | 2.646E-06 | -6.867E-08 |
| 14 | 0 | 1.5256E-03 | -7.9888E-06 | -3.8422E-06 | 2.9943E-08 | 1.7237E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.255 | mm | 0.0277 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.5 for the last distance. There the rays do not meet: they come together 2.7646
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 56.1,
  1.589 for 1.59 / 61.2, 1.639 for 1.64 / 23.5 the focal length is 2.257 mm and the rays meet; with
  the printed ones it is 2.229 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The back focus is printed twice, 3.438 as a sum and in the table, so 0.5 is no misprint of one
  digit. No single digit of the table brings the image there. The lens as printed is sharp at the
  distance used here.
