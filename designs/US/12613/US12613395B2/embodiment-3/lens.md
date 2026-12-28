# Wide-angle lens, 7 elements, 1.77 mm, f/1.79

- lens: US12613395B2/embodiment-3
- source: US12613395B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 1.79
- half_field_deg: 80.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
apparatus". It has 7 elements and 12 aspheric surfaces. The focal length is 1.77 mm at f/1.79, with
a half field of 80.2 degrees.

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
- Half field: 80.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9588 | 0.7 | 1.806 / 40.7 | element 1, asphere |
| 2 | 3.0407 | 3.6 | air | asphere |
| 3 | 40.0821 | 0.7 | 1.693 / 53.2 | element 2, asphere |
| 4 | 4.4819 | 1.527 | air | asphere |
| 5 | 6.7687 | 2.065 | 1.821 / 24.1 | element 3, asphere |
| 6 | infinity | 0.665 | air | asphere |
| 7 | infinity | 0.203 | air | stop |
| 8 | -28.0476 | 2.037 | 1.619 / 63.9 | element 4, asphere |
| 9 | -6.5712 | 0.1 | air | asphere |
| 10 | 5.388 | 5 | 1.619 / 63.9 | element 5, asphere |
| 11 | -1.4333 | 0.005 | 1.55 / 43.9 | element 6, asphere |
| 12 | -1.2862 | 1.711 | 1.821 / 24.1 | element 7, asphere |
| 13 | -3.2891 | 0.502 | air | asphere |
| 14 | infinity | 0.9 | 1.517 / 64.2 |  |
| 15 | infinity | 1.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.00631 | 7.06393E-04 | -4.02987E-05 | 1.12481E-06 | -1.41897E-08 | 7.17527E-11 |
| 2 | -1.29457 | -2.09449E-04 | 2.03316E-04 | -2.52074E-05 | 1.07737E-06 | -8.47552E-09 |
| 3 | 39.0819 | -4.93691E-04 | 2.89405E-04 | -4.9534E-05 | 2.81433E-06 | -5.29771E-08 |
| 4 | 0.0800711 | 1.07149E-02 | -1.06544E-03 | 8.55361E-04 | -1.834E-04 | 1.11169E-05 |
| 5 | 2.28248 | 6.00305E-03 | 2.17414E-04 | 3.3245E-05 | -9.59681E-06 | -4.74206E-07 |
| 6 | 0 | 1.26549E-02 | 8.34904E-04 | 1.89381E-04 | 4.91127E-05 | -2.73829E-05 |
| 8 | -99 | 1.32964E-02 | 3.39468E-04 | -1.01824E-04 | 8.83683E-06 | -6.85641E-07 |
| 9 | -2.86842 | 5.78122E-04 | 2.22485E-04 | -3.21938E-05 | 4.25308E-06 | 9.05699E-07 |
| 10 | -0.546009 | -6.6424E-04 | 2.12001E-04 | -5.66431E-05 | 8.20651E-06 | -4.65049E-07 |
| 11 | -0.927552 | -8.98583E-02 | 3.39579E-02 | -5.71415E-03 | 4.91001E-04 | -1.70026E-05 |
| 12 | -0.952054 | -3.1125E-02 | 1.11076E-02 | -1.63165E-03 | 1.30048E-04 | -4.2953E-06 |
| 13 | -3.55332 | -3.58892E-03 | 1.03849E-03 | -9.82198E-05 | 5.60456E-06 | -1.33233E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.34 | mm | 0.0587 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.24 | mm | 0.0659 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.38 | mm | 0.107 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
