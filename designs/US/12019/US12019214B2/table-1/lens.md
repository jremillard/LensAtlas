# Miniature camera lens, 8 elements, 9 mm, f/1.91

- lens: US12019214B2/table-1
- source: US12019214B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 1.91
- half_field_deg: 23.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 9 mm at f/1.91, with a half
field of 23.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.023 behind surface 1, as printed in the patent.
- F-number 1.91 (focal length divided by entrance pupil diameter).
- Half field: 23.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.206 | 0.855 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 4.778 | 0.052 | air | asphere |
| 3 | 2.761 | 0.3 | 1.6800 / 18.40 | element 2, asphere |
| 4 | 2.336 | 0.114 | air | asphere |
| 5 | 4.511 | 1.144 | 1.5444 / 55.82 | element 3, asphere |
| 6 | 24.831 | 0.164 | air | asphere |
| 7 | 4.984 | 0.322 | 1.6800 / 18.40 | element 4, asphere |
| 8 | 5.084 | 0.841 | air | asphere |
| 9 | 24.491 | 0.38 | 1.6800 / 18.40 | element 5, asphere |
| 10 | 12.736 | 0.752 | air | asphere |
| 11 | -19.830 | 0.5 | 1.6800 / 18.40 | element 6, asphere |
| 12 | -10.294 | 0.369 | air | asphere |
| 13 | 8.035 | 0.507 | 1.5444 / 55.82 | element 7, asphere |
| 14 | 4.554 | 1.332 | air | asphere |
| 15 | -6.262 | 0.507 | 1.5444 / 55.82 | element 8, asphere |
| 16 | -54.159 | 0.4 | air | asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 18 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.12086 | 1.1593E-03 | 9.7283E-04 | 4.5026E-04 | -1.0841E-03 | 6.5748E-04 | -2.0337E-04 | 3.4768E-05 | -3.1172E-06 | 1.1386E-07 |
| 2 | 2.8533 | -6.8101E-02 | 8.4704E-02 | -5.5922E-02 | 2.0524E-02 | -3.6117E-03 | -7.8703E-05 | 1.5399E-04 | -2.5096E-05 | 1.3456E-06 |
| 3 | -9.994 | -1.6519E-02 | -1.8343E-02 | 4.5549E-02 | -3.7554E-02 | 1.723E-02 | -4.8187E-03 | 8.1917E-04 | -7.7849E-05 | 3.1661E-06 |
| 4 | -7.3056 | 9.488E-02 | -1.5629E-01 | 1.0176E-01 | -1.9923E-02 | -9.3273E-03 | 6.496E-03 | -1.6147E-03 | 1.8994E-04 | -8.8008E-06 |
| 5 | 2.7231 | 7.6779E-02 | -9.894E-02 | 2.7784E-02 | 3.1499E-02 | -3.1039E-02 | 1.2207E-02 | -2.5328E-03 | 2.729E-04 | -1.2055E-05 |
| 6 | 8.7796 | 8.2664E-03 | -1.6458E-02 | 1.6415E-02 | -5.2536E-03 | -1.0392E-03 | 1.1854E-03 | -3.3235E-04 | 4.1066E-05 | -1.9185E-06 |
| 7 | -20.746 | -1.6326E-02 | -1.1757E-02 | 2.1971E-02 | -1.1199E-02 | 1.3475E-03 | 7.194E-04 | -3.0384E-04 | 4.5042E-05 | -2.4272E-06 |
| 8 | -13.581 | -2.9663E-02 | 5.0123E-03 | 8.4511E-03 | -6.1042E-03 | 1.0697E-03 | 2.8857E-04 | -1.5557E-04 | 2.5277E-05 | -1.4661E-06 |
| 9 | -20.038 | -2.9654E-02 | 7.0306E-03 | 6.053E-03 | -5.8122E-03 | 2.3036E-03 | -5.5316E-04 | 7.8349E-05 | -5.2311E-06 | 0 |
| 10 | -3.1437 | -2.921E-02 | 4.6058E-03 | 7.271E-03 | -7.0093E-03 | 3.3953E-03 | -1.1291E-03 | 2.5178E-04 | -3.344E-05 | 1.9616E-06 |
| 11 | 8.2105 | -4.1289E-03 | -1.1792E-02 | 2.004E-03 | 3.1176E-03 | -3.766E-03 | 1.9185E-03 | -5.5209E-04 | 8.4812E-05 | -5.2296E-06 |
| 12 | -6.8897 | -1.7775E-03 | -1.2024E-02 | 6.489E-03 | -2.1223E-03 | 2.1651E-04 | 8.4148E-05 | -3.8258E-05 | 6.5855E-06 | -4.1844E-07 |
| 13 | -5.1327 | -6.2486E-02 | -2.6149E-03 | 9.1246E-03 | -6.1863E-03 | 2.7918E-03 | -8.4945E-04 | 1.6304E-04 | -1.781E-05 | 8.4571E-07 |
| 14 | -8.3693 | -5.0491E-02 | 4.9865E-03 | 1.5984E-03 | -1.1989E-03 | 3.9907E-04 | -7.7218E-05 | 8.672E-06 | -5.2331E-07 | 1.3267E-08 |
| 15 | -0.28135 | -2.0511E-02 | 3.9654E-03 | -1.0332E-03 | 2.3578E-04 | -1.5251E-05 | -3.0704E-06 | 6.0102E-07 | -3.8255E-08 | 8.592E-10 |
| 16 | -30 | -2.75E-02 | 4.7835E-03 | -9.6947E-04 | 1.9577E-04 | -2.4993E-05 | 1.4715E-06 | 6.4911E-09 | -5.1869E-09 | 1.8769E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.106 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 4.8 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 4 mm.
