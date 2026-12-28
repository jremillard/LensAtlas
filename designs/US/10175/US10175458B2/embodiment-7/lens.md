# Miniature camera lens, 5 elements, 8.82 mm, f/2.82

- lens: US10175458B2/embodiment-7
- source: US10175458B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.82
- f_number: 2.82
- half_field_deg: 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.82 mm at f/2.82, with a half field of 15.7 degrees.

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
- Half field: 15.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.3 | 1.883 / 40.8 |  |
| 2 | infinity | 1.06 | air |  |
| 3 | infinity | -0.56 | air | stop |
| 4 | 2.134 | 1.079 | 1.545 / 56.1 | element 1, asphere |
| 5 | -10.364 | 0.091 | air | asphere |
| 6 | -3.04 | 0.372 | 1.639 / 23.3 | element 2, asphere |
| 7 | 2.186 | 0.116 | air | asphere |
| 8 | 1.637 | 1.025 | 1.66 / 20.4 | element 3, asphere |
| 9 | 10.359 | 0.381 | air | asphere |
| 10 | -1.796 | 0.35 | 1.639 / 23.3 | element 4, asphere |
| 11 | -2.607 | 0.346 | air | asphere |
| 12 | -46.68 | 0.499 | 1.544 / 56 | element 5, asphere |
| 13 | -200 | 3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.273 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.011539 | -6.2727E-03 | -2.2886E-03 | -4.5969E-04 | -3.5255E-05 | -9.1778E-05 | 0 |
| 5 | 4.0906 | 5.1584E-02 | -2.5462E-02 | -4.3351E-03 | 5.7551E-03 | -1.6913E-03 | 1.8589E-04 |
| 6 | -0.16303 | 2.0292E-01 | -1.544E-01 | 8.3841E-02 | -3.1251E-02 | 6.5926E-03 | -5.6079E-04 |
| 7 | -0.20382 | -2.7941E-02 | 2.0421E-01 | -3.5376E-01 | 3.1018E-01 | -1.2965E-01 | 1.9736E-02 |
| 8 | -0.1409 | -1.864E-01 | 2.5653E-01 | -3.1616E-01 | 2.2398E-01 | -7.3636E-02 | 8.1864E-03 |
| 9 | 1.6628 | -3.9517E-02 | 2.659E-02 | -6.4304E-02 | 4.1599E-02 | 4.7085E-03 | -5.7766E-03 |
| 10 | -0.11262 | 1.5157E-01 | 1.9259E-02 | -1.4437E-01 | 1.4478E-01 | -5.6801E-02 | 5.1333E-03 |
| 11 | -0.52455 | 1.2044E-01 | 5.1338E-02 | -1.0774E-01 | 1.1552E-01 | -6.2406E-02 | 1.314E-02 |
| 12 | 35.282 | -1.2267E-01 | 5.1687E-02 | -4.6477E-02 | 4.0035E-02 | -2.1902E-02 | 5.8309E-03 |
| 13 | -90 | -1.0037E-01 | 3.1136E-02 | -1.4939E-02 | 3.7773E-03 | -4.6775E-04 | -6.6419E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.82 | mm | 0.0353 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.94 | mm | 0.0155 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.86 | mm | 0.0869 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -112.05 | mm | 0.896 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
