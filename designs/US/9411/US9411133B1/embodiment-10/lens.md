# Miniature camera lens, 5 elements, 5.38 mm, f/2.5

- lens: US9411133B1/embodiment-10
- source: US9411133B1
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.38
- f_number: 2.5
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.38 mm at f/2.5, with a half field of 21.8 degrees.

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
- Half field: 21.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.559 | 0.683 | 1.544 / 55.9 | element 1, asphere |
| 3 | 51.241 | 0.04 | air | asphere |
| 4 | 3.732 | 0.438 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.493 | 0.402 | air | asphere |
| 6 | 9.507 | 0.319 | 1.544 / 55.9 | element 3, asphere |
| 7 | -82.417 | 0.88 | air | asphere |
| 8 | -2.158 | 0.415 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.129 | 0.24 | air | asphere |
| 10 | 10.48 | 0.364 | 1.634 / 23.8 | element 5, asphere |
| 11 | 3.325 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.07386 | -3.174E-03 | 3.5648E-02 | -4.5503E-02 | -3.6188E-02 | 8.6312E-02 | -4.0934E-02 | 0 |
| 3 | -90 | -6.0369E-02 | 1.436E-01 | -8.6641E-02 | -2.1269E-02 | 4.1585E-02 | -1.9558E-02 | 0 |
| 4 | -46.096 | -1.1147E-01 | 2.0409E-01 | 3.2756E-02 | -2.5326E-01 | 1.9645E-01 | -5.2856E-02 | 0 |
| 5 | -5.901 | -6.3352E-02 | 2.2776E-01 | -2.3686E-01 | 5.8897E-01 | -6.3571E-01 | 2.5615E-01 | 0 |
| 6 | -90 | -2.9902E-01 | 5.9401E-01 | -1.7728E+00 | 4.9037E+00 | -6.5923E+00 | 4.2448E+00 | -1.0781E+00 |
| 7 | 20 | -1.4325E-01 | 2.075E-01 | -1.3892E-01 | 6.0949E-01 | -6.2432E-01 | 1.8408E-01 | 0 |
| 8 | -11.65 | -1.4294E-01 | 1.3965E-01 | -7.0446E-02 | 3.6697E-02 | -2.4991E-02 | 1.0121E-02 | -1.7097E-03 |
| 9 | 0.35889 | 4.1185E-02 | -1.5228E-01 | 2.8529E-01 | -2.0162E-01 | 6.9491E-02 | -1.1659E-02 | 7.1893E-04 |
| 10 | -37.416 | -3.4929E-01 | 9.621E-02 | 4.0474E-02 | -2.4638E-02 | 4.6654E-03 | -3.4958E-04 | 1.1138E-05 |
| 11 | -28.637 | -2.9034E-01 | 1.5588E-01 | -6.4132E-02 | 1.9477E-02 | -4.3998E-03 | 8.4542E-04 | -7.7827E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.38 | mm | 0.0215 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.25 | mm | 0.034 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.68 | mm | 0.125 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 48.21 | mm | 0.386 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.84 | mm | 0.0627 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
