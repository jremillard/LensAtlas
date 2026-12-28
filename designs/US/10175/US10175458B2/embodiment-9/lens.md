# Miniature camera lens, 5 elements, 8.6 mm, f/2.8

- lens: US10175458B2/embodiment-9
- source: US10175458B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.6
- f_number: 2.8
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.6 mm at f/2.8, with a half field of 16.1 degrees.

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
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.588 | air | stop |
| 2 | 2.173 | 0.927 | 1.545 / 56.1 | element 1, asphere |
| 3 | -18.361 | 0.2 | air | asphere |
| 4 | -3.388 | 0.35 | 1.639 / 23.3 | element 2, asphere |
| 5 | 2.378 | 0.163 | air | asphere |
| 6 | 1.853 | 0.795 | 1.66 / 20.4 | element 3, asphere |
| 7 | 40.696 | 0.243 | air | asphere |
| 8 | -1.831 | 0.389 | 1.66 / 20.4 | element 4, asphere |
| 9 | -2.999 | 0.247 | air | asphere |
| 10 | 3.355 | 0.45 | 1.544 / 56 | element 5, asphere |
| 11 | 3.645 | 4.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.11391 | -9.2218E-03 | 7.316E-03 | -6.3045E-03 | 2.2396E-03 | -3.8429E-04 | 0 |
| 3 | -90 | 3.3812E-02 | 5.4551E-02 | -1.0866E-01 | 7.5085E-02 | -2.411E-02 | 2.9944E-03 |
| 4 | 0.54254 | 2.1019E-01 | -1.5229E-01 | 3.6706E-02 | 1.8877E-02 | -1.3318E-02 | 2.2539E-03 |
| 5 | -0.69401 | 7.8241E-02 | -8.8424E-02 | 2.5318E-02 | 1.1983E-02 | -5.8691E-03 | 9.7001E-05 |
| 6 | -0.19563 | -1.1439E-01 | 4.3733E-02 | -7.645E-04 | -3.3624E-02 | 2.7842E-02 | -6.3927E-03 |
| 7 | 86.918 | -6.1835E-02 | -2.1966E-02 | 1.2908E-01 | -1.5821E-01 | 8.4547E-02 | -1.6403E-02 |
| 8 | -0.63684 | 1.7764E-01 | -6.2465E-02 | 6.9917E-02 | -1.0146E-01 | 6.3968E-02 | -1.4556E-02 |
| 9 | 0.25779 | 1.2385E-01 | 6.8054E-02 | -1.3705E-01 | 1.0545E-01 | -4.371E-02 | 8.1961E-03 |
| 10 | -34.17 | -8.9311E-02 | 1.2593E-02 | -4.3051E-02 | 5.5447E-02 | -3.3319E-02 | 7.5188E-03 |
| 11 | -49.565 | -4.3846E-02 | -5.7253E-02 | 6.8887E-02 | -4.3583E-02 | 1.4165E-02 | -1.9437E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.21 | mm | 0.0657 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 50.15 | mm | 0.401 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
