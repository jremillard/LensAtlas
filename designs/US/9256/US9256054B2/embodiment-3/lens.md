# Miniature camera lens, 6 elements, 2.78 mm, f/2.3

- lens: US9256054B2/embodiment-3
- source: US9256054B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.78
- f_number: 2.3
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.78 mm at f/2.3,
with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop |
| 2 | 1.715 | 0.25 | 1.603 / 38 | element 1, asphere |
| 3 | 4.215 | 0.035 | air | asphere |
| 4 | 3.108 | 0.361 | 1.544 / 55.9 | element 2, asphere |
| 5 | 7.829 | 0.05 | air | asphere |
| 6 | 3.009 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.685 | 0.154 | air | asphere |
| 8 | 5.125 | 0.309 | 1.53 / 55.8 | element 4, asphere |
| 9 | -7.537 | 0.285 | air | asphere |
| 10 | -2.513 | 0.272 | 1.65 / 21.4 | element 5, asphere |
| 11 | -4.431 | 0.035 | air | asphere |
| 12 | 1.089 | 0.671 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.973 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5098 | -1.1391E-01 | -5.5349E-02 | -3.589E-01 | 7.2515E-01 | -1.1192E+00 | 1.4804E+00 | 0 |
| 3 | -1.3461 | -1.4239E-01 | -4.3596E-01 | 8.1379E-01 | 2.8553E-01 | -1.6346E+00 | 1.238E+00 | 0 |
| 4 | 3.6122 | 1.1482E-01 | -3.3194E-01 | 1.1988E-01 | 2.1991E+00 | -3.1161E+00 | -3.3031E-01 | 0 |
| 5 | -90 | -1.2397E-01 | 8.9093E-02 | -2.7215E+00 | 3.9313E+00 | 1.9145E+00 | -4.453E+00 | 0 |
| 6 | -10.307 | -5.0305E-01 | 1.6758E-02 | -7.7776E-01 | -1.5808E+00 | 1.0944E+01 | -9.1003E+00 | 0 |
| 7 | -10.671 | -1.2437E-01 | 2.4043E-01 | -2.8249E+00 | 1.0173E+01 | -1.6114E+01 | 9.5068E+00 | 0 |
| 8 | -90 | 3.5163E-02 | -1.9659E-01 | 1.2428E+00 | -3.0279E+00 | 1.0144E-01 | 7.968E+00 | -8.4328E+00 |
| 9 | -6.7476 | -2.2735E-02 | -7.1052E-01 | 2.6692E+00 | -5.0652E+00 | 5.162E+00 | -2.0569E+00 | 0 |
| 10 | -50 | 5.1389E-01 | -2.5914E+00 | 8.464E+00 | -2.2645E+01 | 3.7847E+01 | -3.4585E+01 | 1.2846E+01 |
| 11 | -12.492 | -3.4345E-01 | 1.8933E+00 | -5.6498E+00 | 8.9998E+00 | -8.0961E+00 | 3.782E+00 | -6.9747E-01 |
| 12 | -17.233 | -5.0815E-01 | 2.8136E-01 | -6.4635E-02 | 5.0463E-03 | 6.4105E-03 | 5.6469E-04 | -1.3543E-03 |
| 13 | -5.2669 | -2.2421E-01 | 1.3904E-01 | -5.7943E-02 | 9.51E-03 | 3.7537E-04 | -1.8603E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.0111 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.22 | mm | 0.0738 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.45 | mm | 0.0516 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.46 | mm | 0.0757 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 16.86 | mm | 0.135 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
