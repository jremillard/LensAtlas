# Miniature camera lens, 7 elements, 4.34 mm, f/2

- lens: US8947788B2/embodiment-2
- source: US8947788B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.34
- f_number: 2
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.34 mm at f/2, with a half field of
39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0004 | 0.267 | 1.64 / 23.3 | element 1, asphere |
| 2 | 3.2863 | 0.262 | air | asphere |
| 3 | infinity | -0.212 | air | stop |
| 4 | 2.08568 | 0.605 | 1.544 / 55.9 | element 2, asphere |
| 5 | 24.1896 | 0.225 | air | asphere |
| 6 | 2.338 | 0.27 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.85379 | 0.43 | air | asphere |
| 8 | 10.3702 | 0.669 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.2396 | 0.343 | air | asphere |
| 10 | -1.12395 | 0.312 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.79723 | 0.05 | air | asphere |
| 12 | 6.692 | 0.591 | 1.535 / 56.3 | element 6, asphere |
| 13 | -1.74302 | 0.208 | air | asphere |
| 14 | -8.5712 | 0.87 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.61474 | 0.7 | air | asphere |
| 16 | infinity | 0.2 | 1.516 / 64.1 |  |
| 17 | infinity | 0.312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -18.8822 | -2.05662E-02 | 3.33322E-03 | -6.92096E-04 | 1.46409E-03 | -3.52848E-04 | 0 |
| 2 | -19.9587 | -3.06678E-02 | 1.54661E-02 | -7.82046E-03 | 5.58844E-03 | -1.19318E-03 | 0 |
| 4 | -3.39052 | -1.19377E-02 | 6.25126E-02 | -5.6864E-02 | 2.94485E-02 | -5.33189E-03 | -1.19682E-03 |
| 5 | -1 | -2.19227E-02 | 2.52136E-02 | -8.03234E-03 | -2.66862E-02 | 2.45491E-02 | -7.62808E-03 |
| 6 | -3.38341 | -1.18247E-01 | 7.25706E-02 | -6.5774E-02 | 3.75162E-02 | -1.74387E-02 | 3.17469E-03 |
| 7 | -3.23623 | -7.87347E-02 | 4.92939E-02 | -2.91904E-02 | 1.00812E-02 | -3.33547E-03 | 5.16458E-04 |
| 8 | -1 | -2.63338E-02 | -1.03501E-02 | 6.93688E-03 | -3.52315E-03 | -8.44741E-04 | 4.91546E-04 |
| 9 | -0.320247 | -2.11376E-02 | -2.0743E-02 | 3.79361E-03 | -2.4699E-04 | 1.5071E-04 | 1.92558E-04 |
| 10 | -1.69142 | 1.27414E-01 | -1.46717E-01 | 9.27011E-02 | -3.75321E-02 | 1.17194E-02 | -1.81681E-03 |
| 11 | -1.28637 | 4.3841E-02 | -4.33653E-02 | 2.70102E-02 | -9.9971E-03 | 2.52409E-03 | -2.76705E-04 |
| 12 | -1 | -8.75369E-02 | 2.92389E-02 | -7.75804E-03 | 7.24668E-04 | 4.83313E-05 | -5.83671E-06 |
| 13 | -7.19242 | -1.5892E-02 | -2.36127E-03 | 8.86321E-03 | -3.32322E-03 | 5.24353E-04 | -3.1862E-05 |
| 14 | -18.9184 | -4.40176E-02 | 8.86032E-03 | -4.08014E-04 | 3.70251E-06 | 7.68168E-07 | -3.39695E-07 |
| 15 | -7.67113 | -2.15024E-02 | 3.48346E-03 | -5.16814E-04 | 4.4865E-05 | -3.00049E-06 | 1.0943E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.34 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.95 | mm | 0.128 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.15 | mm | 0.0332 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.88 | mm | 0.143 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.62 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.72 | mm | 0.0458 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.47 | mm | 0.0198 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
