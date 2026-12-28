# Wide-angle lens, 6 elements, 2.12 mm, f/2.25

- lens: US10025072B2/embodiment-7
- source: US10025072B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.25
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.12 mm at f/2.25, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.039 | air | stop |
| 2 | 1.764 | 0.309 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.813 | 0.138 | air | asphere |
| 4 | -30.623 | 0.311 | 1.544 / 55.9 | element 2, asphere |
| 5 | -5.211 | -0.19 | air | asphere |
| 6 | infinity | 0.265 | air |  |
| 7 | -15.369 | 0.21 | 1.66 / 20.4 | element 3, asphere |
| 8 | -21.025 | 0.109 | air | asphere |
| 9 | -1.251 | 0.503 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.617 | 0.03 | air | asphere |
| 11 | -2.315 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | -13.185 | 0.03 | air | asphere |
| 13 | 0.767 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.527 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11208 | -8.7272E-02 | -1.7396E-01 | 2.3792E-01 | -4.2769E+00 | 0 | 0 | 0 |
| 3 | -67.961 | -2.2576E-01 | -1.3368E+00 | 2.4798E+00 | -1.3105E+01 | 0 | 0 | 0 |
| 4 | -70.655 | -4.1162E-01 | 2.0746E-01 | -1.2693E+01 | 4.3879E+01 | -1.0888E+02 | 0 | 0 |
| 5 | -4.9796 | -7.2948E-01 | -1.0429E-01 | -2.2165E+00 | 3.0756E+00 | -9.2686E-01 | 0 | 0 |
| 7 | -77.49 | -1.0077E+00 | -5.6722E-01 | -5.1437E+00 | 2.3541E+01 | -2.5822E+01 | 8.6298E+00 | 0 |
| 8 | -19.667 | -1.3796E-01 | -1.8547E+00 | 2.9833E+00 | -1.3726E+00 | 4.5341E-02 | 6.388E-02 | 0 |
| 9 | -9.3054 | -4.764E-01 | 9.6533E-01 | -5.6247E+00 | 1.6037E+01 | -1.8694E+01 | 9.3099E+00 | -1.6407E+00 |
| 10 | -2.0648 | -4.3383E-01 | 9.4187E-01 | -3.2421E+00 | 6.3978E+00 | -5.3684E+00 | 1.99E+00 | -2.7281E-01 |
| 11 | -1 | 6.8343E-01 | -8.6515E-01 | 5.3191E-01 | -1.9425E-01 | 2.3409E-02 | 8.1232E-03 | -2.0814E-03 |
| 12 | -1 | 4.9129E-01 | -6.732E-01 | 4.7051E-01 | -2.055E-01 | 5.6487E-02 | -8.821E-03 | 5.7794E-04 |
| 13 | -3.9587 | -1.2613E-01 | -9.7457E-02 | 1.2309E-01 | -5.1549E-02 | 1.0909E-02 | -1.1615E-03 | 4.7968E-05 |
| 14 | -3.149 | -1.882E-01 | 9.391E-02 | -4.3243E-02 | 1.5783E-02 | -3.9139E-03 | 5.4103E-04 | -3.0044E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.29 | mm | 0.0343 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.5 | mm | 0.092 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -87.87 | mm | 0.703 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.32 | mm | 0.0506 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
