# Wide-angle lens, 6 elements, 2.2 mm, f/1.95

- lens: US10025072B2/embodiment-2
- source: US10025072B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 1.95
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.2 mm at f/1.95, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.382 | 0.227 | 1.545 / 56 | element 1, asphere |
| 2 | 2.447 | 0.019 | air | asphere |
| 3 | infinity | 0.033 | air | stop |
| 4 | 2.363 | 0.371 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.876 | -0.084 | air | asphere |
| 6 | infinity | 0.294 | air |  |
| 7 | -13.688 | 0.21 | 1.639 / 23.5 | element 3, asphere |
| 8 | 8.911 | 0.106 | air | asphere |
| 9 | -1.695 | 0.654 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.706 | 0.03 | air | asphere |
| 11 | -1.585 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | -3.098 | 0.03 | air | asphere |
| 13 | 0.694 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.5 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.3189 | -2.26E-01 | 2.6041E-01 | -1.9313E+00 | 2.6804E+00 | 0 | 0 | 0 |
| 2 | -20.713 | -4.5121E-01 | -2.2161E-01 | -8.1567E-01 | 5.1197E+00 | 0 | 0 | 0 |
| 4 | -3.7225 | -4.5361E-01 | 1.1137E+00 | -8.9193E+00 | 2.9803E+01 | -2.8316E+01 | 0 | 0 |
| 5 | -1 | -3.1427E-01 | -3.5937E-01 | -2.0307E-01 | 1.2992E+00 | -6.5211E-01 | 0 | 0 |
| 7 | -90 | -7.4883E-01 | -2.3652E-01 | -7.1075E+00 | 1.9757E+01 | -1.9017E+01 | 6.2666E+00 | 0 |
| 8 | -43.405 | -3.3496E-01 | 1.021E-01 | -7.5052E-01 | 1.0186E+00 | -4.1478E-01 | 4.4348E-02 | 0 |
| 9 | -56.444 | -1.4649E+00 | 6.4751E+00 | -1.5247E+01 | 1.9923E+01 | -1.4145E+01 | 5.0182E+00 | -6.889E-01 |
| 10 | -1.5416 | -1.0319E-01 | 3.7528E-01 | -1.5876E+00 | 2.1675E+00 | -9.7154E-01 | 3.8604E-02 | 4.1251E-02 |
| 11 | -1 | 1.2804E+00 | -2.1457E+00 | 2.0528E+00 | -1.1953E+00 | 4.1316E-01 | -8.0502E-02 | 6.8445E-03 |
| 12 | -24.531 | 9.4733E-01 | -1.6235E+00 | 1.4534E+00 | -7.7134E-01 | 2.3936E-01 | -3.9781E-02 | 2.6988E-03 |
| 13 | -3.1858 | -6.6469E-02 | -1.2648E-01 | 1.1127E-01 | -6.4018E-02 | 2.6472E-02 | -5.7869E-03 | 4.7275E-04 |
| 14 | -3.0884 | -7.4584E-02 | -5.4466E-02 | 6.6068E-02 | -3.2286E-02 | 8.0794E-03 | -1.0055E-03 | 4.9285E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 73.68 | mm | 0.589 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.42 | mm | 0.0674 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.95 | mm | 0.0716 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated -9.02422): steep thin meniscus, rounding of the
  printed data alone spans -9.18 to -8.87.
