# Miniature camera lens, 6 elements, 3.98 mm, f/1.76

- lens: US10613297B2/embodiment-12
- source: US10613297B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 1.76
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.98 mm at f/1.76, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.39 | air | stop |
| 2 | 1.678 | 0.698 | 1.545 / 56.1 | element 1, asphere |
| 3 | 9.08 | 0.07 | air | asphere |
| 4 | 13.36 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.268 | 0.189 | air | asphere |
| 6 | infinity | 0.182 | air |  |
| 7 | 17.997 | 0.487 | 1.66 / 20.4 | element 3, asphere |
| 8 | 39.139 | 0.247 | air | asphere |
| 9 | -2.985 | 0.622 | 1.544 / 56 | element 4, asphere |
| 10 | -1.462 | 0.04 | air | asphere |
| 11 | 2.728 | 0.34 | 1.66 / 20.4 | element 5, asphere |
| 12 | 1.971 | 0.521 | air | asphere |
| 13 | 3.184 | 0.35 | 1.511 / 56.8 | element 6, asphere |
| 14 | 1.402 | 0.3 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11929 | -8.1933E-03 | 1.3222E-02 | -4.0956E-02 | 3.8576E-02 | -1.8634E-02 | -1.5629E-03 | 0 |
| 3 | -94.727 | -1.0336E-01 | 1.2461E-01 | 1.8111E-03 | -1.5828E-01 | 1.2311E-01 | -3.124E-02 | 0 |
| 4 | -99 | -1.6063E-01 | 3.2697E-01 | -1.7072E-01 | -9.3184E-02 | 1.5156E-01 | -4.4827E-02 | 0 |
| 5 | -15.689 | -6.8406E-02 | 2.4706E-01 | -2.5563E-01 | 2.1133E-01 | -1.4691E-01 | 7.08E-02 | 0 |
| 7 | -44.747 | -1.6044E-01 | 1.2792E-01 | -5.1425E-01 | 9.8225E-01 | -1.1282E+00 | 6.6253E-01 | -1.401E-01 |
| 8 | -99 | -1.0498E-01 | 6.5582E-02 | -1.2241E-01 | 1.2927E-01 | -8.3758E-02 | 3.0649E-02 | -3.2528E-03 |
| 9 | -6.2725 | -1.7817E-02 | 7.3036E-02 | -4.5582E-02 | 2.0941E-02 | -5.5919E-03 | 5.1351E-04 | 0 |
| 10 | -1.5286 | -1.1705E-02 | 4.4642E-02 | -3.8735E-02 | 3.7107E-02 | -1.5035E-02 | 2.3061E-03 | -8.9059E-05 |
| 11 | 0.013668 | -1.3062E-01 | 3.8617E-02 | -1.8471E-02 | 3.7801E-03 | -8.1126E-04 | 1.6766E-04 | 0 |
| 12 | -1.6078 | -1.5095E-01 | 6.5293E-02 | -2.6317E-02 | 6.5902E-03 | -9.2379E-04 | 7.0135E-05 | -2.5032E-06 |
| 13 | -35.359 | -2.3132E-01 | 8.355E-02 | -1.4417E-02 | 2.158E-03 | -3.8381E-04 | 4.6868E-05 | -2.3118E-06 |
| 14 | -7.0632 | -1.4465E-01 | 6.4228E-02 | -2.2142E-02 | 5.43E-03 | -8.5E-04 | 7.4693E-05 | -2.7523E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.6 | mm | 0.0768 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 50.02 | mm | 0.4 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.6 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.09 | mm | 0.105 | printed | TABLE-US-00033 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.25 | mm | 0.042 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
