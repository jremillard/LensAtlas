# Wide-angle lens, 6 elements, 2.1 mm, f/2.35

- lens: US11106012B2/embodiment-1
- source: US11106012B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.35
- half_field_deg: 58.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
2.1 mm at f/2.35, with a half field of 58.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.478 | 0.717 | 1.515 / 56.6 | element 1, asphere |
| 2 | -100 | 0.36 | air | asphere |
| 3 | 2.906 | 0.343 | 1.584 / 28.2 | element 2, asphere |
| 4 | 2.29 | 0.246 | air | asphere |
| 5 | infinity | -0.033 | air | stop |
| 6 | 3.094 | 0.892 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.126 | -0.116 | air | asphere |
| 8 | infinity | 0.205 | air |  |
| 9 | 3.266 | 0.264 | 1.65 / 21.4 | element 4, asphere |
| 10 | 1.662 | 0.537 | air | asphere |
| 11 | -2.2 | 0.806 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.807 | 0.101 | air | asphere |
| 13 | 1.648 | 0.34 | 1.607 / 26.6 | element 6, asphere |
| 14 | 0.639 | 0.4 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.329 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.5779 | 1.6994E-01 | -1.14E-01 | 6.7831E-02 | -2.7168E-02 | 6.7097E-03 | -8.6194E-04 | 3.8658E-05 |
| 2 | -90 | 2.8603E-01 | -8.1153E-02 | -2.5561E-01 | 9.2406E-01 | -1.056E+00 | 4.9829E-01 | 0 |
| 3 | 1.5757 | -8.5309E-03 | -9.8556E-02 | 3.3903E-01 | -1.8968E-01 | 0 | 0 | 0 |
| 4 | -13.883 | 1.4528E-01 | -2.6914E-02 | 6.6672E-01 | -5.4942E-01 | 0 | 0 | 0 |
| 6 | 15.684 | -7.7827E-02 | -2.4655E-01 | 6.4331E-01 | -2.3565E+00 | 0 | 0 | 0 |
| 7 | 0.075745 | -1.483E-01 | 5.943E-01 | -1.5045E+00 | 2.2914E+00 | -3.6786E+00 | 4.3926E+00 | -2.7756E+00 |
| 9 | -3.8037 | -4.7389E-01 | 7.8552E-01 | -1.8698E+00 | 4.2329E+00 | -8.1341E+00 | 8.9452E+00 | -4.3694E+00 |
| 10 | -1.6639 | -2.8926E-01 | 1.9595E-01 | 1.9356E-01 | -6.9351E-01 | 7.7775E-01 | -4.2275E-01 | 9.3128E-02 |
| 11 | 1.0668 | 1.5807E-01 | -1.1769E-01 | -7.9647E-02 | 2.0068E-01 | -1.0098E-01 | 1.4715E-02 | 7.3752E-04 |
| 12 | -1.4161 | 2.95E-01 | -3.7411E-01 | 2.5701E-01 | -1.4091E-01 | 7.0989E-02 | -2.1063E-02 | 2.432E-03 |
| 13 | -39.666 | -1.442E-01 | -1.9017E-02 | -8.7993E-03 | 3.0125E-02 | -1.2957E-02 | 2.2141E-03 | -1.3885E-04 |
| 14 | -5.2577 | -1.3898E-01 | 6.7514E-02 | -2.6823E-02 | 7.2638E-03 | -1.3014E-03 | 1.3874E-04 | -6.4712E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.02 | mm | 0.0562 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.26 | mm | 0.186 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.57 | mm | 0.0446 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.97 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
