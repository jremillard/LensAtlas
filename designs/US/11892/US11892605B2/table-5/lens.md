# Camera lens, 6 elements, 11.6 mm, f/2.23

- lens: US11892605B2/table-5
- source: US11892605B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.6
- f_number: 2.23
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 11.6 mm at f/2.23, with a half field of 32.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.24 behind surface 9, as printed in the patent. The patent counts it from the front of the
  first lens: 3.91 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.91 | air | printed place of the stop |
| 2 | 9.307 | 0.89 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -17.651 | 0.483 | air | 2 in the patent, asphere |
| 4 | 4.784 | 0.488 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 2.889 | 0.811 | air | 4 in the patent, asphere |
| 6 | -16.796 | 0.536 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -13.886 | 0.03 | air | 6 in the patent, asphere |
| 8 | 15.079 | 0.432 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 12.828 | 0.42 | air | 8 in the patent, asphere |
| 10 | 8.898 | 0.95 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -9.61 | 3.739 | air | 10 in the patent, asphere |
| 12 | -8.561 | 2.835 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 12.229 | 1.995 | air | 12 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.5674 | -6.2307E-05 | -6.7634E-05 | -2.5029E-05 | 1.3043E-05 | -2.8434E-06 | 3.5904E-07 | -2.6728E-08 |
| 3 | -7.6925 | 3.3416E-03 | -9.481E-04 | 2.7714E-04 | -5.926E-05 | 8.8179E-06 | -8.8378E-07 | 5.6958E-08 |
| 4 | -6.6335 | -9.66E-03 | -2.4058E-03 | 9.7829E-04 | -1.667E-04 | 4.1416E-07 | 6.4351E-06 | -1.3772E-06 |
| 5 | -3.4148 | -5.1549E-03 | -3.2009E-03 | 1.2965E-03 | -2.7891E-04 | 4.7457E-05 | -8.0342E-06 | 1.0487E-06 |
| 6 | 41.722 | 1.3243E-02 | -9.3703E-03 | 4.6375E-03 | -1.9817E-03 | 7.063E-04 | -1.8216E-04 | 2.9243E-05 |
| 7 | 25.456 | 1.5418E-03 | -6.473E-03 | 2.7654E-03 | -2.7124E-04 | -1.5077E-04 | 5.4028E-05 | -7.2609E-06 |
| 8 | -29.082 | -1.8229E-02 | 1.3552E-02 | -7.1267E-03 | 3.4905E-03 | -1.211E-03 | 2.6363E-04 | -3.4034E-05 |
| 9 | -5.6939 | -2.6903E-02 | 1.8261E-02 | -8.7828E-03 | 3.3605E-03 | -8.8064E-04 | 1.4363E-04 | -1.286E-05 |
| 10 | 1.0795 | -1.8362E-02 | 7.156E-03 | -3.8291E-03 | 1.7977E-03 | -5.8789E-04 | 1.2899E-04 | -1.7739E-05 |
| 11 | 8.2539 | -2.2777E-03 | 1.0291E-03 | -8.579E-04 | 5.4347E-04 | -2.0913E-04 | 5.2841E-05 | -8.2877E-06 |
| 12 | -8.1323 | -7.7315E-03 | 1.8829E-04 | 1.4112E-05 | -4.1405E-06 | 4.8037E-07 | -2.0736E-08 | 2.8488E-10 |
| 13 | 2.3764 | -4.3433E-03 | 1.8399E-04 | -8.1697E-06 | 2.4346E-07 | -3.9072E-09 | 2.9494E-11 | -9.4742E-14 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.075E-09 | -1.7743E-11 |
| 3 | -2.1441E-09 | 3.6171E-11 |
| 4 | 1.2889E-07 | -4.7476E-09 |
| 5 | -6.6185E-08 | 9.6822E-10 |
| 6 | -2.547E-06 | 9.1366E-08 |
| 7 | 4.3145E-07 | -8.7244E-09 |
| 8 | 2.3788E-06 | -6.9562E-08 |
| 9 | 4.6172E-07 | 1.6439E-09 |
| 10 | 1.3835E-06 | -4.7078E-08 |
| 11 | 7.4121E-07 | -2.8727E-08 |
| 12 | 0 | 0 |
| 13 | 7.1991E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.6 deg | 7.5 | mm | 0.15 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Corrected on 2026-12-30: the stop is 0.24 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the fourth and the
  fifth lens, and the printed distance of 3.91 leads there. At half to two thirds of the field the
  light spot is now 22 micrometers (rms radius); before, it was 155.
