# Wide-angle lens, 5 elements, 2.14 mm, f/2.49

- lens: US11693217B2/table-3
- source: US11693217B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.14
- f_number: 2.49
- half_field_deg: 51.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.14 mm at f/2.49, with a
half field of 51.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 370 from surface 1.
- Stop: 0.0313 in front of surface 1.
- F-number 2.49 (focal length divided by entrance pupil diameter).
- Half field: 51.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.1295 | 0.4319 | 1.55 / 55.8 | element 1, asphere |
| 2 | -1.8318 | 0.1947 | air | asphere |
| 3 | 2.4813 | 0.3474 | 1.68 / 19.2 | element 2, asphere |
| 4 | 1.9215 | 0.1801 | air | asphere |
| 5 | -2.1062 | 0.7436 | 1.55 / 55.8 | element 3, asphere |
| 6 | -0.8976 | 0.059 | air | asphere |
| 7 | -1.3142 | 0.15 | 1.67 / 20.4 | element 4, asphere |
| 8 | -1.0979 | 0.0986 | air | asphere |
| 9 | 0.7861 | 0.2888 | 1.54 / 55.8 | element 5, asphere |
| 10 | 0.4472 | 0.6943 | air | asphere |
| 11 | infinity | 0.1878 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.1568 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.0538E+12 | -1.4953E-02 | -5.9509E-04 | -1.3022E-06 | -8.0341E-06 | -2.1368E-05 | -1.6395E-05 | 1.0783E-05 | -1.4734E-05 | -1.1643E-05 |
| 2 | 2.8916 | -5.2224E-02 | 2.7239E-03 | -3.4343E-04 | 1.7539E-05 | -8.3347E-06 | -7.0154E-06 | -3.7365E-06 | -1.5175E-06 | -1.4702E-07 |
| 3 | -33.1818 | -9.272E-02 | 1.8806E-02 | -1.772E-04 | -6.9077E-04 | 1.5341E-04 | 6.6936E-05 | 1.1872E-05 | 2.1428E-05 | 1.6833E-06 |
| 4 | -7.2754 | -4.9653E-02 | 1.2569E-02 | -2.3173E-03 | -1.1164E-03 | -8.1411E-05 | -1.7703E-04 | -7.4297E-05 | -5.3118E-05 | -3.4534E-05 |
| 5 | -37.4143 | 5.6451E-02 | 1.6635E-02 | -3.9482E-03 | 5.4994E-04 | 1.715E-04 | -8.4264E-05 | -9.8585E-06 | -2.9744E-05 | 8.1853E-06 |
| 6 | -0.3931 | 7.5277E-02 | 1.1647E-01 | -2.0712E-02 | 4.3999E-03 | -2.8999E-03 | 1.9648E-03 | -3.6714E-04 | 1.2699E-04 | -1.6103E-05 |
| 7 | 0.5443 | -7.3051E-02 | 1.2384E-01 | -1.4008E-02 | -1.0817E-03 | -6.8132E-04 | 1.7914E-03 | -8.0244E-04 | 1.4921E-04 | -1.9515E-07 |
| 8 | -0.5053 | 7.2623E-01 | -3.028E+00 | 5.1176E+00 | -4.7494E+00 | 4.4404E+00 | -5.0478E+00 | 4.0384E+00 | -1.6913E+00 | 2.799E-01 |
| 9 | -2.6613 | -1.287E+00 | 2.4019E-01 | 5.0542E-04 | -2.4385E-02 | -1.7282E-02 | -2.3145E-03 | 3.3958E-03 | 7.1231E-04 | -9.6672E-04 |
| 10 | -3.1347 | -9.7022E-01 | 9.652E-02 | -1.1715E-02 | -3.3133E-03 | 2.3118E-03 | -1.1275E-02 | -8.2141E-04 | -4.3683E-03 | -5.9503E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.0255 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 55.8, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 2.139 mm
  and the rays meet; with the printed ones it is 2.12 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 2.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 2.45 mm.
