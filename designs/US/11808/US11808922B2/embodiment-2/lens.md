# Wide-angle lens, 6 elements, 2.259 mm, f/2.2

- lens: US11808922B2/embodiment-2
- source: US11808922B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.259
- f_number: 2.2
- half_field_deg: 58.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 2.259 mm at f/2.2, with a half field of
58.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.56 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.852 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.852 | air | printed place of the stop |
| 2 | 21.054 | 0.292 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 1.989 | 0.514 | air | 2 in the patent, asphere |
| 4 | 3.201 | 0.938 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -1.067 | 0.031 | air | 4 in the patent, asphere |
| 6 | -4.585 | 0.21 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 3.743 | 0.391 | air | 6 in the patent, asphere |
| 8 | 2.477 | 0.454 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 2.317 | 0.209 | air | 8 in the patent, asphere |
| 10 | 4.627 | 0.421 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -3.645 | 0.209 | air | 10 in the patent, asphere |
| 12 | 0.99 | 0.439 | 1.661 / 20.53 | 11 in the patent, element 6, asphere |
| 13 | 0.714 | 0.547 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.375 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 192.95 | 3.3932E-01 | -3.681E-01 | 3.8565E-01 | -2.986E-01 | 1.2239E-01 | -2.0529E-02 | 4.5618E-04 |
| 3 | -1.6382 | 5.8504E-01 | -1.9857E-01 | -4.0011E-01 | 4.3226E+00 | -1.0665E+01 | 1.2699E+01 | -6.258E+00 |
| 4 | -26.827 | 1.1602E-01 | 4.8175E-02 | -2.1542E+00 | 1.1879E+01 | -3.7608E+01 | 6.0592E+01 | -4.1289E+01 |
| 5 | -5.5896 | 4.2945E-01 | -5.2371E+00 | 2.048E+01 | -4.8544E+01 | 6.854E+01 | -5.3101E+01 | 1.721E+01 |
| 6 | -200 | 3.8297E-01 | -3.7342E+00 | 1.2389E+01 | -2.5661E+01 | 3.2163E+01 | -2.2434E+01 | 6.7965E+00 |
| 7 | -185.42 | 1.5189E-01 | -9.8794E-01 | 2.1734E+00 | -3.097E+00 | 2.7776E+00 | -1.4142E+00 | 3.2864E-01 |
| 8 | -9.2218 | -2.0932E-01 | 4.325E-01 | -5.2865E-01 | 4.3156E-01 | -2.2494E-01 | 6.8569E-02 | -9.6308E-03 |
| 9 | -24.092 | -4.9673E-02 | -4.077E-01 | 7.3018E-01 | -6.668E-01 | 3.7169E-01 | -1.1336E-01 | 1.4E-02 |
| 10 | 2.2728 | 4.1614E-01 | -6.7968E-01 | 7.3832E-01 | -6.507E-01 | 3.3065E-01 | -8.5357E-02 | 8.9298E-03 |
| 11 | -2.6322 | 1.8378E-01 | 5.5074E-01 | -1.0881E+00 | 8.2438E-01 | -3.2982E-01 | 6.8301E-02 | -5.7294E-03 |
| 12 | -3.7486 | -2.7973E-01 | 1.8493E-01 | -2.8172E-01 | 2.793E-01 | -1.439E-01 | 3.6284E-02 | -3.5364E-03 |
| 13 | -3.033 | -1.9358E-01 | 7.9758E-02 | -1.4727E-02 | -2.8847E-03 | 1.989E-03 | -3.6453E-04 | 2.3402E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.259 | mm | 0.00904 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.45 deg | 2.88 | mm | 0.0576 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.56 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.852 leads there.
