# Zoom lens, 7 elements, 9.1 to 18.54 mm, f/3.35 to 4.9

- lens: US11966031B2/example-2
- source: US11966031B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 9.1 to 18.54
- f_number: 3.35 to 4.9
- half_field_deg: 12.6 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, zoom imaging
apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length is
9.1 to 18.54 mm at f/3.35 to 4.9, with a half field of 12.6 to 6.1 degrees. The table gives 8
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d4 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 9.1 | 3.35 | 12.6 | infinity | 4.841 | 1.161 | 1.912 |
| 2 | 12.82 | 4.03 | 9 | infinity | 2.897 | 1.856 | 3.161 |
| 3 | 14.16 | 4.24 | 8.1 | infinity | 2.36 | 2.278 | 3.276 |
| 4 | 15.1 | 4.38 | 7.6 | infinity | 2.021 | 2.62 | 3.272 |
| 5 | 18.98 | 4.9 | 6.1 | infinity | 0.846 | 4.497 | 2.571 |
| 6 | 9.05 | 3.35 | 12.6 | 800 | 4.841 | 1.261 | 1.811 |
| 7 | 14.01 | 4.25 | 8.1 | 800 | 2.36 | 2.481 | 3.073 |
| 8 | 18.54 | 4.9 | 6.1 | 800 | 0.846 | 4.904 | 2.164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.815 | 2.219 | 1.660 / 20.4 | element 1, asphere |
| 2 | -83.754 | 0.291 | air | asphere |
| 3 | 3.662 | 0.543 | 1.566 / 37.4 | element 2, asphere |
| 4 | 1.449 | d4 | air | asphere |
| 5 | infinity | -0.276 | air | stop |
| 6 | 2.976 | 1.607 | 1.534 / 55.9 | element 3, asphere |
| 7 | -3.170 | 0.057 | air | asphere |
| 8 | -3.016 | 1 | 1.639 / 23.5 | element 4, asphere |
| 9 | -10.924 | d9 | air | asphere |
| 10 | -10.053 | 0.94 | 1.660 / 20.4 | element 5, asphere |
| 11 | 5.187 | 0.104 | air | asphere |
| 12 | 3.404 | 2.081 | 1.705 / 14.0 | element 6, asphere |
| 13 | 7.142 | d13 | air | asphere |
| 14 | 59.681 | 1.779 | 1.607 / 26.6 | element 7, asphere |
| 15 | -13.616 | 1 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 | prism, filter or cover glass |
| 17 | infinity | 2.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.7263E-03 | -6.0541E-04 | 2.2687E-04 | -3.6953E-05 | 2.3785E-06 | 1.4803E-07 | -1.8144E-08 |
| 2 | 0 | -1.3888E-03 | 7.6824E-03 | -4.748E-03 | 2.725E-03 | -1.0244E-03 | 2.0344E-04 | -1.5345E-05 |
| 3 | -0.10038 | -1.3672E-01 | 5.0636E-02 | -7.9552E-03 | -2.2241E-03 | 1.287E-03 | -2.1772E-04 | 1.257E-05 |
| 4 | -2.4788 | -1.1136E-01 | 6.8988E-02 | -2.8262E-02 | 7.1935E-03 | -1.0107E-03 | 6.0969E-05 | -6.6661E-07 |
| 6 | -0.047274 | -1.5142E-03 | 8.2314E-04 | -4.1274E-04 | 4.4239E-05 | -3.6188E-06 | 3.2596E-06 | -1.0775E-06 |
| 7 | -0.26204 | -1.4967E-02 | 6.8646E-02 | -5.9598E-02 | 2.7716E-02 | -7.0771E-03 | 9.0266E-04 | -4.2744E-05 |
| 8 | -0.16191 | -6.5223E-03 | 6.39E-02 | -5.7005E-02 | 2.7439E-02 | -7.2173E-03 | 9.4506E-04 | -4.5173E-05 |
| 9 | -4.5671 | 1.1906E-02 | 3.7729E-03 | -1.5032E-03 | -6.3714E-05 | 5.5379E-04 | -2.2742E-04 | 2.9947E-05 |
| 10 | -10.42 | 1.9998E-02 | -1.2575E-02 | 8.1526E-03 | -3.7328E-03 | 1.0444E-03 | -1.7068E-04 | 1.3688E-05 |
| 11 | -4.6698 | 4.9868E-02 | -6.0096E-02 | 4.9776E-02 | -2.3936E-02 | 6.2081E-03 | -7.3059E-04 | 2.0169E-05 |
| 12 | -0.54137 | 1.9974E-02 | -4.1041E-02 | 3.5232E-02 | -1.6997E-02 | 4.5431E-03 | -5.9853E-04 | 2.7299E-05 |
| 13 | 6.058 | -3.2449E-03 | -1.1085E-03 | 4.8707E-04 | 1.3547E-04 | -2.1312E-04 | 7.6227E-05 | -9.179E-06 |
| 14 | 99 | 2.7196E-03 | -5.7753E-04 | 2.0808E-04 | -5.0401E-05 | 3.4217E-06 | 9.7236E-07 | -1.5099E-07 |
| 15 | 0.48995 | 3.0275E-03 | -7.2961E-04 | 3.4272E-04 | -1.2302E-04 | 2.5833E-05 | -2.8349E-06 | 1.229E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1 | mm | 0.0364 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.18 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.82 | mm | 0.0513 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.18 | mm | 0.00641 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 14.16 | mm | 0.0566 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.18 | mm | 0.00718 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 15.1 | mm | 0.0604 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 2.18 | mm | 0.00998 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 18.98 | mm | 0.0759 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 2.18 | mm | 0.0319 | printed | TABLE-US-00004 or the text next to it |
| f_6 | focal length | position 6 | 9.05 | mm | 0.0362 | printed | TABLE-US-00004 or the text next to it |
| bf_6 | paraxial image distance from the last surface | position 6, object at 800 mm | 2.18 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_7 | focal length | position 7 | 14.01 | mm | 0.056 | printed | TABLE-US-00004 or the text next to it |
| bf_7 | paraxial image distance from the last surface | position 7, object at 800 mm | 2.18 | mm | 0.00701 | printed | TABLE-US-00004 or the text next to it |
| f_8 | focal length | position 8 | 18.54 | mm | 0.0742 | printed | TABLE-US-00004 or the text next to it |
| bf_8 | paraxial image distance from the last surface | position 8, object at 800 mm | 2.18 | mm | 0.0248 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Positions 6 to 8 are for an object at 800 mm.
