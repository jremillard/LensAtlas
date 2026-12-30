# Miniature camera lens, 6 elements, 3.11 mm, f/2.12

- lens: US12174347B2/table-1
- source: US12174347B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.11
- f_number: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.11 mm at f/2.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.2184 behind surface 1, as printed in the patent.
- F-number 2.12 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.52.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3784 | 0.3656 | 1.55 / 56.1 | element 1, asphere |
| 2 | 2.9084 | 0.2614 | air | asphere |
| 3 | -10.6170 | 0.3641 | 1.55 / 56.1 | element 2, asphere |
| 4 | -3.2344 | 0.0401 | air | asphere |
| 5 | -7.5411 | 0.2154 | 1.68 / 19.2 | element 3, asphere |
| 6 | -61.1691 | 0.1002 | air | asphere |
| 7 | 6.3609 | 0.2294 | 1.67 / 20.4 | element 4, asphere |
| 8 | 3.9489 | 0.2931 | air | asphere |
| 9 | -2.7529 | 0.6771 | 1.55 / 56.1 | element 5, asphere |
| 10 | -0.7961 | 0.2761 | air | asphere |
| 11 | -103.4599 | 0.4449 | 1.54 / 55.7 | element 6, asphere |
| 12 | 0.9708 | 0.5546 | air | asphere |
| 13 | infinity | 0.2165 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.0731 | 1.0532E-01 | 2.7705E+00 | -6.913E+01 | 1.071E+03 | -1.0978E+04 | 7.7547E+04 | -3.8716E+05 | 1.3846E+06 | -3.5554E+06 |
| 2 | 9.0011 | -1.2817E-02 | -1.4475E+00 | 4.3171E+01 | -7.9637E+02 | 9.5134E+03 | -7.7332E+04 | 4.4056E+05 | -1.7872E+06 | 5.1832E+06 |
| 3 | -6.7236 | -1.6596E-01 | 5.7156E-01 | -8.994E+00 | 7.7086E+01 | -4.2486E+02 | 1.5277E+03 | -3.574E+03 | 5.2376E+03 | -4.3649E+03 |
| 4 | 0 | 7.6586E-02 | -4.3324E+00 | 3.6779E+01 | -2.6167E+02 | 1.4232E+03 | -5.5567E+03 | 1.5255E+04 | -2.9102E+04 | 3.7726E+04 |
| 5 | 0 | 2.8285E-01 | -2.3374E+00 | -8.7673E+00 | 2.6255E+02 | -2.6631E+03 | 1.6984E+04 | -7.4892E+04 | 2.3551E+05 | -5.3311E+05 |
| 6 | 89.8845 | 1.8787E-01 | -1.1636E+00 | 6.0042E+00 | -3.148E+01 | 1.206E+02 | -3.1422E+02 | 5.5029E+02 | -6.3887E+02 | 4.7306E+02 |
| 7 | -82.693 | -4.1525E-01 | 1.5226E-01 | 1.4712E+00 | -7.0485E+00 | 1.6814E+01 | -1.7213E+01 | -1.9957E+00 | 2.213E+01 | -2.1961E+01 |
| 8 | 0 | -4.2901E-01 | 7.4381E-01 | -4.0672E+00 | 2.2259E+01 | -8.7618E+01 | 2.4062E+02 | -4.6604E+02 | 6.4328E+02 | -6.3154E+02 |
| 9 | 0 | -2.4096E-02 | 1.9979E-01 | -1.2951E+00 | 4.2339E+00 | -8.6359E+00 | 1.0815E+01 | -8.3573E+00 | 4.02E+00 | -1.193E+00 |
| 10 | -1 | 3.5579E-01 | -8.1451E-01 | 1.6534E+00 | -1.8833E+00 | -2.5587E+00 | 1.672E+01 | -3.7319E+01 | 4.9974E+01 | -4.4341E+01 |
| 11 | -81.9805 | 1.2309E-02 | -3.2988E-01 | 4.4035E-01 | -1.5366E-01 | -3.0433E-01 | 5.1499E-01 | -4.0302E-01 | 1.9695E-01 | -6.4629E-02 |
| 12 | -4.597 | -1.2292E-01 | 8.3489E-02 | -6.9623E-02 | 6.9575E-02 | -5.7899E-02 | 3.387E-02 | -1.373E-02 | 3.9075E-03 | -7.865E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0424 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 3.105 mm
  and the rays meet; with the printed ones it is 3.074 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent prints the aspheric terms only up to A20, although they still grow at that power. The
  faces are right to about 0.35 mm from the axis, half of the aperture; outside of that the printed
  terms give no usable face, and the higher ones are not in the text.
