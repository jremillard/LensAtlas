# Miniature camera lens, 5 elements, 6.16 mm, f/2.8

- lens: US8335043B2/table-1
- source: US8335043B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.16
- f_number: 2.8
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image taking optical system". It
has 5 elements and 8 aspheric surfaces. The focal length is 6.16 mm at f/2.8, with a half field of
39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.875357 | 1.328 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.265205 | 1.932 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 5.470139 | 0.811 | 1.53 / 55.8 | element 2, asphere |
| 5 | 7194.67097 | 0.07 | air | asphere |
| 6 | 4.331176 | 1.351 | 1.64 / 60.1 | element 3 |
| 7 | -4.392633 | 0.1 | air |  |
| 8 | -11.686665 | 0.507 | 1.65 / 21.4 | element 4, asphere |
| 9 | 5.209464 | 0.68 | air | asphere |
| 10 | 3.185043 | 0.651 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.814553 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.769 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.03286 | 4.54889E-02 | -1.28042E-02 | 1.05708E-03 | -2.47035E-05 |
| 2 | -1.6095 | 3.20471E-02 | -1.86184E-02 | 2.03593E-03 | 5.6958E-05 |
| 4 | 16.4298 | -1.26675E-03 | -1.35269E-02 | 9.61447E-03 | -5.57727E-03 |
| 5 | -1508970000 | 2.94663E-03 | 1.11736E-03 | -6.99908E-05 | 5.87777E-05 |
| 8 | 36.7474 | -3.4108E-02 | -1.44674E-05 | 2.04694E-03 | -1.50537E-04 |
| 9 | -68.5832 | -8.64489E-03 | -3.52037E-03 | 7.61484E-04 | 3.41826E-05 |
| 10 | -87.3125 | -5.08651E-02 | 2.1741E-02 | -3.59485E-03 | 2.39369E-04 |
| 11 | -200 | -7.06759E-02 | 1.69818E-02 | -2.67181E-04 | -1.04383E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.16 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.79 | mm | 0.238 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.33 | mm | 0.0826 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -116.74 | mm | 0.934 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
