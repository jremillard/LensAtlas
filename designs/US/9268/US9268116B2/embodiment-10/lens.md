# Miniature camera lens, 6 elements, 3.74 mm, f/2.23

- lens: US9268116B2/embodiment-10
- source: US9268116B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.23
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.74 mm at f/2.23, with a
half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.463 | 0.565 | 1.544 / 55.9 | element 1, asphere |
| 3 | -27.626 | 0.05 | air | asphere |
| 4 | -4.112 | 0.23 | 1.632 / 23.4 | element 2, asphere |
| 5 | -30.905 | 0.411 | air | asphere |
| 6 | -7.028 | 0.21 | 1.64 / 23.3 | element 3, asphere |
| 7 | -21.93 | 0.05 | air | asphere |
| 8 | -11.801 | 0.409 | 1.535 / 56.3 | element 4, asphere |
| 9 | 9.059 | 0.09 | air | asphere |
| 10 | 15.581 | 0.803 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.117 | 0.185 | air | asphere |
| 12 | -4.892 | 0.62 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.253 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.4077 | 1.3815E-01 | -8.9194E-02 | 2.5408E-01 | -6.7475E-01 | 8.4996E-01 | -4.9201E-01 |
| 3 | -10.459 | -7.9686E-02 | 1.0719E-01 | -7.1259E-02 | -3.8997E-01 | 7.3662E-01 | -4.0012E-01 |
| 4 | -28.384 | -4.2738E-02 | 1.2186E-01 | 2.8217E-01 | -1.2773E+00 | 1.7794E+00 | -7.4908E-01 |
| 5 | 3 | 2.7396E-02 | 8.6705E-02 | -1.149E-01 | 7.9771E-02 | -1.219E-01 | 1.633E-01 |
| 6 | -30 | -3.7734E-01 | 3.105E-02 | -2.5798E-01 | 5.9581E-01 | -2.9837E-01 | 0 |
| 7 | -30 | -2.2568E-01 | -9.4975E-03 | 9.0841E-02 | 9.6897E-02 | -2.0428E-02 | -1.9584E-02 |
| 8 | 3 | -1.2954E-02 | 4.6049E-03 | 1.4314E-02 | -1.9955E-03 | 6.0048E-03 | -2.7848E-03 |
| 9 | -30 | -6.1297E-02 | -4.2322E-02 | -9.868E-03 | 5.4813E-03 | 5.1323E-03 | 7.1285E-04 |
| 10 | -30 | 4.2726E-02 | -1.254E-03 | -1.3291E-01 | 1.3244E-01 | -6.3553E-02 | 1.2124E-02 |
| 11 | -5.076 | -3.6925E-02 | 1.6222E-01 | -1.1038E-01 | 3.2626E-02 | -4.5165E-03 | 2.3012E-04 |
| 12 | -9.2765 | -4.4735E-02 | -2.6653E-02 | 2.5519E-02 | -7.3833E-03 | 9.5619E-04 | -4.1725E-05 |
| 13 | -7.4572 | -6.4802E-02 | 2.326E-02 | -6.9756E-03 | 1.315E-03 | -1.6361E-04 | 9.5475E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.53 | mm | 0.0602 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.26 | mm | 0.13 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.52 | mm | 0.0762 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
