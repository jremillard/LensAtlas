# Wide-angle lens, 6 elements, 3.07 mm, f/1.95

- lens: US10082646B2/embodiment-1
- source: US10082646B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 1.95
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.07 mm at f/1.95, with a half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.246 | 0.275 | 1.545 / 56.1 | element 1, asphere |
| 2 | 100 | -0.026 | air | asphere |
| 3 | infinity | 0.18 | air | stop |
| 4 | -8.083 | 0.494 | 1.534 / 55.9 | element 2, asphere |
| 5 | -1.94 | -0.235 | air | asphere |
| 6 | infinity | 0.265 | air |  |
| 7 | 2.634 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 8 | 1.65 | 0.487 | air | asphere |
| 9 | -1.509 | 0.286 | 1.614 / 26 | element 4, asphere |
| 10 | -3.235 | 0.03 | air | asphere |
| 11 | -82.771 | 0.756 | 1.544 / 56 | element 5, asphere |
| 12 | -0.686 | 0.03 | air | asphere |
| 13 | 11.827 | 0.5 | 1.544 / 56 | element 6, asphere |
| 14 | 0.724 | 0.6 | air | asphere |
| 15 | infinity | 0.1 | 1.517 / 64.2 |  |
| 16 | infinity | 0.656 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4546 | -1.1948E-01 | -1.6719E-01 | 3.0792E-01 | -7.9723E-01 | 8.8593E-01 | -3.0794E-01 | 0 |
| 2 | -90 | -1.1399E-01 | -7.0465E-02 | -7.0072E-02 | 2.3293E-01 | -1.6088E-01 | 9.6032E-02 | 0 |
| 4 | 73.713 | 5.0529E-02 | -9.2977E-02 | 4.159E-01 | -1.8937E+00 | 4.065E+00 | -3.9842E+00 | 1.3023E+00 |
| 5 | 0.42174 | -5.8051E-03 | -1.139E-01 | -8.6648E-02 | 8.5121E-01 | -2.3342E+00 | 2.7021E+00 | -1.1989E+00 |
| 7 | -85.907 | 1.4945E-01 | -1.3734E+00 | 3.1165E+00 | -4.7471E+00 | 4.0731E+00 | -1.5538E+00 | 1.3436E-01 |
| 8 | -14.112 | 1.0784E-01 | -4.9897E-01 | 8.6308E-01 | -9.8713E-01 | 7.3034E-01 | -3.0982E-01 | 5.4519E-02 |
| 9 | -3.442 | 1.505E-01 | -7.8198E-01 | 1.6475E+00 | -1.7224E+00 | 1.0512E+00 | -3.8522E-01 | 6.774E-02 |
| 10 | -71.12 | -1.2599E-01 | 3.1902E-02 | 4.4577E-02 | -2.5845E-01 | 3.4276E-01 | -1.8938E-01 | 4.0167E-02 |
| 11 | -90 | -1.8179E-01 | 4.8169E-01 | -6.234E-01 | 4.7701E-01 | -2.1863E-01 | 5.3906E-02 | -5.5184E-03 |
| 12 | -3.1443 | -6.8708E-02 | -5.5956E-02 | 2.9046E-01 | -2.4627E-01 | 9.3501E-02 | -1.7163E-02 | 1.2347E-03 |
| 13 | -6.963 | 8.0343E-03 | -4.6193E-02 | 1.6616E-02 | -1.1386E-03 | -4.0754E-04 | 8.4328E-05 | -4.8221E-06 |
| 14 | -5.5435 | -4.2621E-02 | 1.083E-02 | -3.3854E-03 | 8.4739E-04 | -1.3887E-04 | 1.263E-05 | -4.7645E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.15 | mm | 0.0492 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.64 | mm | 0.0611 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.92 | mm | 0.0394 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
