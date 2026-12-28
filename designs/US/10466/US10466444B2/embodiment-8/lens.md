# Miniature camera lens, 6 elements, 6.75 mm, f/2.12

- lens: US10466444B2/embodiment-8
- source: US10466444B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.75
- f_number: 2.12
- half_field_deg: 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.75 mm at f/2.12, with a half field of 16.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.083 | 1.538 | 1.544 / 55.9 | element 1, asphere |
| 2 | -10.165 | 0.06 | air | asphere |
| 3 | -57.64 | 0.22 | 1.584 / 28.2 | element 2, asphere |
| 4 | 5.564 | 0.192 | air | asphere |
| 5 | infinity | -0.132 | air | stop |
| 6 | 5.676 | 0.377 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.148 | 0.089 | air | asphere |
| 8 | 5.896 | 0.547 | 1.614 / 26 | element 4, asphere |
| 9 | 2.297 | 1.434 | air | asphere |
| 10 | -9.168 | 0.26 | 1.584 / 28.2 | element 5, asphere |
| 11 | -14.204 | 0.079 | air | asphere |
| 12 | -4.558 | 0.766 | 1.66 / 20.4 | element 6, asphere |
| 13 | -5.017 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.11271 | 9.6864E-06 | -2.221E-03 | 1.7494E-03 | -6.7044E-04 | 6.0636E-05 | 0 | 0 |
| 2 | 7.3522 | -8.7774E-02 | 1.8822E-01 | -1.3275E-01 | 4.2923E-02 | -5.1683E-03 | 0 | 0 |
| 3 | 27.567 | -1.7982E-01 | 2.7907E-01 | -1.4248E-01 | 2.5651E-02 | 1.2729E-03 | 0 | 0 |
| 4 | 3.9566 | 1.6228E-01 | -7.923E-01 | 1.3022E+00 | -8.6463E-01 | 2.1053E-01 | 0 | 0 |
| 6 | 13.58 | 3.5941E-01 | -1.1298E+00 | 1.6457E+00 | -1.0796E+00 | 2.5657E-01 | 0 | 0 |
| 7 | -99 | -1.2565E-02 | 4.0995E-02 | 4.4515E-02 | -1.6856E-01 | 8.3367E-02 | 0 | 0 |
| 8 | 23.819 | -2.2007E-01 | 3.3569E-01 | -3.5016E-01 | 1.1839E-01 | 2.6675E-02 | -1.3185E-02 | 0 |
| 9 | 2.9876 | -1.0139E-01 | 2.2255E-01 | -4.9944E-01 | 6.7584E-01 | -4.7274E-01 | 1.3159E-01 | 0 |
| 10 | -99 | -4.3649E-02 | -5.08E-01 | 7.4229E-01 | -8.9621E-01 | 9.3651E-01 | -6.328E-01 | 1.7309E-01 |
| 11 | 0 | 6.7345E-01 | -1.4871E+00 | 1.5684E+00 | -1.0782E+00 | 4.8181E-01 | -1.3021E-01 | 1.6122E-02 |
| 12 | -38.222 | 5.4798E-01 | -8.3424E-01 | 6.6916E-01 | -3.1804E-01 | 8.7687E-02 | -1.2897E-02 | 7.8475E-04 |
| 13 | -2.0282 | 6.5914E-03 | -6.6964E-02 | 8.8512E-02 | -4.8635E-02 | 1.3263E-02 | -1.8506E-03 | 1.0974E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.75 | mm | 0.027 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.67 | mm | 0.0694 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 106.15 | mm | 0.849 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.51 | mm | 0.0521 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.12 | mm | 0.361 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -224.18 | mm | 1.79 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
