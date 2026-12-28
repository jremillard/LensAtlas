# Miniature camera lens, 7 elements, 4.01 mm, f/2

- lens: USRE46711E/embodiment-1
- source: USRE46711E
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2
- half_field_deg: 44.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.01 mm at f/2, with a half
field of 44.3 degrees.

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
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.232 | air | stop |
| 2 | 2.43471 | 0.432 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.1844 | 0.129 | air | asphere |
| 4 | 2.61713 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.06755 | 0.227 | air | asphere |
| 6 | 8.4272 | 0.408 | 1.544 / 55.9 | element 3, asphere |
| 7 | 50.0975 | 0.148 | air | asphere |
| 8 | 8.6163 | 0.475 | 1.544 / 55.9 | element 4, asphere |
| 9 | -10.6575 | 0.369 | air | asphere |
| 10 | -1.13539 | 0.26 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.8719 | 0.046 | air | asphere |
| 12 | 5.0955 | 0.96 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.22451 | 0.26 | air | asphere |
| 14 | -39.871 | 0.519 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.08625 | 0.8 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.82712 | -1.74532E-03 | 1.66444E-02 | 4.28966E-03 | -3.07413E-02 | 3.78197E-02 | -1.23654E-02 |
| 3 | 4.62437 | -5.83063E-02 | 9.03971E-02 | -3.60302E-02 | -1.36439E-02 | 1.65731E-02 | -1.71803E-03 |
| 4 | -11.3191 | -1.16345E-01 | 1.17622E-01 | -7.66726E-02 | 7.44823E-03 | 1.44225E-02 | -1.00255E-02 |
| 5 | -6.38616 | -6.30254E-02 | 5.70756E-02 | -2.83491E-02 | 6.65499E-03 | -8.04619E-03 | 2.81404E-03 |
| 6 | 0 | -3.22408E-03 | -2.88888E-03 | 4.75917E-04 | -2.13932E-03 | 0 | 0 |
| 7 | 0 | -2.22211E-02 | 1.62467E-03 | -2.71793E-03 | -1.57662E-03 | 0 | 0 |
| 8 | -14.1923 | -4.89368E-02 | -9.79475E-03 | 8.35766E-03 | -3.63072E-03 | -2.59001E-03 | 1.02823E-03 |
| 9 | 3 | -2.77627E-02 | -2.66788E-02 | 4.86057E-03 | 7.65106E-05 | -1.00897E-04 | 1.39343E-04 |
| 10 | -1.91162 | 1.27682E-01 | -1.56846E-01 | 9.93741E-02 | -4.10875E-02 | 1.33686E-02 | -2.16846E-03 |
| 11 | -2.91712 | 4.41976E-02 | -4.96816E-02 | 2.88045E-02 | -1.07348E-02 | 2.93622E-03 | -3.46573E-04 |
| 12 | 1.52786 | -6.23424E-02 | 2.96152E-02 | -8.05261E-03 | 7.04579E-04 | 2.48481E-05 | -5.10512E-06 |
| 13 | -5.57551 | -1.65595E-02 | 1.1154E-04 | 9.36251E-03 | -3.77558E-03 | 5.7587E-04 | -3.18169E-05 |
| 14 | -11.2826 | -5.43119E-02 | 6.52054E-03 | -1.28046E-04 | 1.85706E-05 | 1.46128E-06 | -5.41596E-07 |
| 15 | -6.42535 | -2.80684E-02 | 4.82354E-03 | -6.50633E-04 | 5.03266E-05 | -2.63079E-06 | 7.71151E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.09 | mm | 0.0567 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.39 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.55 | mm | 0.148 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.83 | mm | 0.0706 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.92 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.93 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
