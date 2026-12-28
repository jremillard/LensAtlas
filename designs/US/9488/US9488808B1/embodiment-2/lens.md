# Miniature camera lens, 6 elements, 6.18 mm, f/3

- lens: US9488808B1/embodiment-2
- source: US9488808B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.18
- f_number: 3
- half_field_deg: 24.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.18 mm at f/3, with a half field of 24.8 degrees.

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
- Half field: 24.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.684 | 0.909 | 1.544 / 55.9 | element 1, asphere |
| 2 | -28.657 | 0.032 | air | asphere |
| 3 | 64.812 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 4 | 3.456 | 0.118 | air | asphere |
| 5 | infinity | 0.206 | air | stop |
| 6 | 417.693 | 0.46 | 1.65 / 21.4 | element 3, asphere |
| 7 | -13.801 | 0.193 | air | asphere |
| 8 | -3.808 | 0.385 | 1.535 / 55.7 | element 4, asphere |
| 9 | -35.505 | 0.35 | air | asphere |
| 10 | 4.183 | 0.34 | 1.614 / 25.6 | element 5, asphere |
| 11 | 5.456 | 1.504 | air | asphere |
| 12 | -2.674 | 0.44 | 1.535 / 55.7 | element 6, asphere |
| 13 | -6.927 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.9943 | 1.5145E-01 | -9.3675E-02 | 6.3668E-02 | -2.7898E-02 | 3.9576E-03 | -2.6528E-04 | 0 |
| 2 | -90 | -1.1312E-01 | 3.4248E-01 | -5.1941E-01 | 4.064E-01 | -1.6201E-01 | 2.5828E-02 | 0 |
| 3 | -88.996 | -1.5699E-01 | 5.3595E-01 | -7.5985E-01 | 6.1262E-01 | -2.6037E-01 | 4.5528E-02 | 0 |
| 4 | 8.0345 | -1.258E-01 | 3.549E-01 | -3.7679E-01 | 2.315E-01 | 9.7626E-02 | -1.3744E-01 | 0 |
| 6 | -90 | -1.3534E-01 | 2.0289E-01 | -2.1876E-02 | 1.3152E-02 | -1.6879E-03 | -2.2607E-02 | 0 |
| 7 | -43.529 | -1.9104E-01 | 3.2045E-01 | -1.5352E-01 | -6.2343E-02 | 2.3727E-01 | -1.3464E-01 | 0 |
| 8 | -12.959 | -1.9982E-01 | 4.826E-01 | -5.5778E-01 | 2.7871E-01 | 3.548E-02 | -5.131E-02 | 0 |
| 9 | 90 | -1.1381E-01 | 4.1034E-01 | -5.5611E-01 | 4.0286E-01 | -1.5224E-01 | 2.535E-02 | 0 |
| 10 | -15.7 | -1.9679E-01 | 1.7804E-01 | -9.3912E-02 | 2.6458E-02 | -3.1006E-03 | -3.8691E-04 | 0 |
| 11 | -45.303 | -1.2469E-01 | 9.4998E-02 | -5.5372E-02 | 3.3669E-02 | -1.5099E-02 | 3.5313E-03 | -3.3755E-04 |
| 12 | 0.15424 | -1.0845E-01 | 1.0688E-01 | -6.1194E-02 | 1.9178E-02 | -2.9566E-03 | 1.9342E-04 | -2.3921E-06 |
| 13 | -13.68 | -1.2308E-01 | 9.0671E-02 | -4.0523E-02 | 9.7491E-03 | -1.198E-03 | 4.7253E-05 | 2.1772E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.18 | mm | 0.0247 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.63 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.57 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.01 | mm | 0.0641 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 26.5 | mm | 0.212 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.45 | mm | 0.0676 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
