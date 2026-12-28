# Camera lens, 6 elements, 11.265 mm, f/2.41

- lens: US11960061B2/embodiment-3
- source: US11960061B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.265
- f_number: 2.41
- half_field_deg: 17.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 11.265 mm at f/2.41, with a half field of
17.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.097 | air | stop in the patent, stop |
| 2 | 2.876 | 1.857 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -6.766 | 0.366 | air | 2 in the patent, asphere |
| 4 | -4.67 | 0.507 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 139.165 | 0.851 | air | 4 in the patent, asphere |
| 6 | 17.379 | 0.243 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 3.586 | 1.089 | air | 6 in the patent, asphere |
| 8 | -6.772 | 0.23 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -7.33 | 0.307 | air | 8 in the patent, asphere |
| 10 | -7.036 | 0.646 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | -4.539 | 0.036 | air | 10 in the patent, asphere |
| 12 | -8.541 | 3.498 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | -29.67 | 0.791 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.334 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19622 | 6.4364E-04 | 1.1108E-04 | -1.0777E-04 | 9.028E-05 | -4.7786E-05 | 1.4941E-05 | -2.8477E-06 |
| 3 | -52.972 | -6.1879E-03 | 7.7193E-03 | -4.9593E-03 | 2.2338E-03 | -7.1618E-04 | 1.5661E-04 | -2.2039E-05 |
| 4 | -33.62 | -1.3508E-02 | 2.2876E-02 | -1.6843E-02 | 9.5333E-03 | -3.859E-03 | 1.0692E-03 | -1.9065E-04 |
| 5 | -99 | 7.2281E-03 | 4.8559E-03 | 3.157E-03 | -5.6118E-03 | 5.1384E-03 | -2.7614E-03 | 9.0068E-04 |
| 6 | 45.679 | -6.2386E-02 | 5.7394E-02 | -2.5889E-02 | 8.8617E-03 | -3.4547E-03 | 1.7097E-03 | -6.3933E-04 |
| 7 | 2.3405 | -5.745E-02 | 5.1972E-02 | -2.7528E-02 | 1.1794E-02 | -5.424E-03 | 2.334E-03 | -6.6493E-04 |
| 8 | 9.5277 | 6.9316E-03 | -6.1579E-02 | 6.1714E-02 | -5.126E-02 | 3.0221E-02 | -1.1219E-02 | 2.2405E-03 |
| 9 | -12.586 | 4.0286E-02 | -7.5577E-02 | 7.2801E-02 | -5.3613E-02 | 2.8988E-02 | -1.0923E-02 | 2.6881E-03 |
| 10 | -58.621 | 1.5067E-02 | -1.7985E-02 | 1.9088E-02 | -1.0624E-02 | 3.4768E-03 | -7.0659E-04 | 8.8018E-05 |
| 11 | -8.3733 | 7.3588E-03 | -2.6604E-02 | 2.3312E-02 | -1.0759E-02 | 3.0459E-03 | -5.3704E-04 | 5.621E-05 |
| 12 | -95.288 | 1.5803E-04 | -1.8116E-02 | 1.8675E-02 | -9.7001E-03 | 2.9983E-03 | -5.701E-04 | 6.5343E-05 |
| 13 | -98.733 | -3.7073E-03 | -2.6176E-04 | 3.0467E-05 | -1.7028E-05 | 4.6118E-06 | -6.5935E-07 | 5.457E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.9847E-07 | -1.3694E-08 |
| 3 | 1.7895E-06 | -6.377E-08 |
| 4 | 1.961E-05 | -8.7922E-07 |
| 5 | -1.6328E-04 | 1.2716E-05 |
| 6 | 1.2859E-04 | -1.085E-05 |
| 7 | 9.5258E-05 | -6.3985E-06 |
| 8 | -1.2438E-04 | -1.7558E-05 |
| 9 | -3.8297E-04 | 2.369E-05 |
| 10 | -6.1714E-06 | 1.8645E-07 |
| 11 | -3.0951E-06 | 6.4892E-08 |
| 12 | -4.1365E-06 | 1.1098E-07 |
| 13 | -2.479E-09 | 4.779E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.265 | mm | 0.0451 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.45 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
