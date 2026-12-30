# Wide-angle lens, 7 elements, 2.53 mm, f/2.75

- lens: US10627607B2/embodiment-5
- source: US10627607B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 2.75
- half_field_deg: 62.33
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus including the same". It has 7 elements and 14 aspheric surfaces. The focal
length is 2.53 mm at f/2.75, with a half field of 62.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.325 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.015 | 1.476 | 1.5441 / 56.09 | element 1, asphere |
| 2 | 4.555 | 2.736 | air | asphere |
| 3 | -6.273 | 2.852 | 1.6142 / 25.59 | element 2, asphere |
| 4 | -4.266 | 0.158 | air | asphere |
| 5 | 3.671 | 1.336 | 1.5441 / 56.09 | element 3, asphere |
| 6 | 10.188 | 0.34 | air | asphere |
| 7 | infinity | 0.028 | air | stop in the patent, stop |
| 8 | 5.437 | 0.952 | 1.5441 / 56.09 | element 4, asphere |
| 9 | -2.143 | 0.049 | air | asphere |
| 10 | -1.829 | 0.591 | 1.65038 / 21.52 | element 5, asphere |
| 11 | -13.784 | 0.23 | air | asphere |
| 12 | 4.859 | 1.07 | 1.5311 / 55.9 | element 6, asphere |
| 13 | -4.922 | 0.172 | air | asphere |
| 14 | 7.296 | 0.941 | 1.5348 / 55.71 | element 7, asphere |
| 15 | 1.751 | 0.38 | air | asphere |
| 16 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.505 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1 | 4.3203E-03 | -2.9164E-04 | 1.1208E-05 | -2.9224E-07 | 4.2773E-09 |
| 2 | -1.9238 | 9.1734E-03 | -3.5354E-04 | -1.4839E-05 | -1.591E-06 | 1.8029E-07 |
| 3 | -0.2149 | 4.5369E-04 | 2.4874E-05 | 7.217E-07 | 2.0799E-08 | -2.2134E-09 |
| 4 | -4.4268 | 2.6659E-04 | -5.9363E-05 | 3.5119E-06 | 6.3006E-08 | 0 |
| 5 | -1.1217 | -6.5306E-03 | -1.4835E-03 | -3.7511E-04 | -4.7896E-05 | 0 |
| 6 | 0 | -4.3693E-02 | -1.3763E-03 | 1.055E-03 | 1.3809E-04 | 0 |
| 8 | 1.6894 | -2.9104E-02 | -2.2295E-02 | 1.1713E-02 | -4.5492E-02 | 4.9519E-16 |
| 9 | 1.8859 | -4.8109E-02 | -1.0648E-01 | 4.3818E-02 | 2.6793E-02 | 4.9519E-16 |
| 10 | 0.4072 | -2.2725E-02 | -8.0761E-02 | 5.2006E-02 | 2.473E-02 | 4.9519E-16 |
| 11 | 0 | -4.2906E-02 | 2.7461E-02 | -3.0452E-03 | 1.0184E-03 | 0 |
| 12 | 2.9904 | -4.6039E-02 | -8.4463E-03 | -5.1335E-04 | 3.9363E-05 | 0 |
| 13 | -34.8764 | 2.6022E-02 | -2.046E-02 | 3.3367E-03 | -1.1112E-04 | 0 |
| 14 | 6.877 | -7.8271E-02 | 9.3639E-03 | 5.9036E-04 | -1.1851E-04 | 0 |
| 15 | -7.0491 | -2.6155E-02 | 2.8461E-03 | -1.9259E-04 | 4.6563E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.53 | mm | 0.0101 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Corrected misprint:** the aspheric term A12 of surface 1 is 4.2773E-09, not 4.7773E-09; one
  digit is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now 1.6, 1.8, 2.7, no light micrometers (rms radius); with the printed value they
  are 1.6, 2.4, 47, no light. No other single wrong digit, sign or power of ten in the table does as
  well, and the printed focal lengths don't depend on this value.
