# Wide-angle lens, 7 elements, 1.16 mm, f/2.4

- lens: US12189091B2/embodiment-2
- source: US12189091B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.16
- f_number: 2.4
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and photographing module". It has 7
elements and 10 aspheric surfaces. The focal length is 1.16 mm at f/2.4, with a half field of 89.95
degrees.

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
- Half field: 89.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.888 | 1.818 | 1.773 / 49.6 | element 1 |
| 2 | 3.75 | 0.661 | air |  |
| 3 | 2.458 | 0.599 | 1.544 / 56 | element 2, asphere |
| 4 | 0.735 | 0.846 | air | asphere |
| 5 | 108.603 | 1.25 | 1.661 / 20.4 | element 3, asphere |
| 6 | -4.064 | 0.069 | air | asphere |
| 7 | infinity | -0.019 | air | stop |
| 8 | 1.772 | 0.575 | 1.544 / 56 | element 4, asphere |
| 9 | -1.06 | 0.044 | air | asphere |
| 10 | -35.644 | 0.36 | 1.661 / 20.4 | element 5, asphere |
| 11 | 1.235 | 0.235 | air | asphere |
| 12 | 7.983 | 1.107 | 1.729 / 54.7 | element 6 |
| 13 | -1.636 | 0.035 | air |  |
| 14 | 5.409 | 0.48 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.749 | 0.253 | air | asphere |
| 16 | infinity | 0.61 | 1.517 / 64.2 |  |
| 17 | infinity | 0.147 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -3.8345 | -1.0446E-02 | -4.8168E-04 | -8.6884E-04 | 4.2689E-04 | -5.1852E-05 | 1.6985E-06 |
| 4 | -0.75782 | 2.74E-02 | 6.3032E-02 | -1.3087E-01 | 2.3784E-01 | -2.2797E-01 | 1.7697E-02 |
| 5 | 350.03 | -7.6238E-02 | 2.6687E-02 | 1.9208E-01 | 1.9208E-01 | -9.1248E-02 | 2.9971E-02 |
| 6 | 29.433 | -2.3055E-01 | 1.1902E+00 | -2.6349E+00 | 4.079E+00 | -1.0659E+00 | 1.4524E+00 |
| 8 | -18.47 | 6.9957E-02 | 1.2927E-01 | -7.6226E-01 | 4.6282E-01 | -2.6007E-01 | 1.9331E+00 |
| 9 | -3.0565 | -9.8075E-02 | -5.8603E-01 | 1.1496E+00 | -1.1148E+00 | -5.2729E-01 | 8.6845E-01 |
| 10 | -99.904 | -3.504E-01 | 1.3787E-01 | -2.3625E-01 | 4.383E-01 | 1.5883E-02 | -4.492E-01 |
| 11 | -8.2396 | 1.1503E-02 | 3.5331E-02 | 9.1308E-04 | -3.4285E-03 | -1.6462E-02 | 4.5765E-03 |
| 14 | -84.961 | -1.9959E-01 | -2.6054E-02 | 3.6438E-02 | -1.324E-02 | -1.1609E-04 | -4.6953E-04 |
| 15 | -6.2486 | -1.5029E-01 | 3.9303E-02 | -8.6875E-03 | 2.526E-04 | 4.796E-05 | 2.5092E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.95 | mm | 0.0716 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.19 | mm | 0.0175 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.78 | mm | 0.0142 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.09 | mm | 0.0327 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful values** `f_element3` (calculated 5.95277), `f_element5` (calculated -1.79883),
  `f_element7` (calculated -4.12575): element focal lengths computed at about 546 nm, not with the
  d-line index 1.661/20.4.
