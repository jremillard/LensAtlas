# Miniature camera lens, 6 elements, 4.25 mm, f/2.8

- lens: US9110279B2/table-4
- source: US9110279B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.8
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system for
pickup". It has 6 elements and 12 aspheric surfaces. The focal length is 4.25 mm at f/2.8, with a
half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.555 | 0.534 | 1.535 / 56.3 | element 1, asphere |
| 2 | -13.417 | 0.011 | air | asphere |
| 3 | infinity | 0.12 | air | stop |
| 4 | -13.101 | 0.328 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.396 | 0.34 | air | asphere |
| 6 | 9.544 | 0.27 | 1.634 / 23.8 | element 3, asphere |
| 7 | 10.51 | 0.355 | air | asphere |
| 8 | -2.747 | 0.477 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.611 | 0.137 | air | asphere |
| 10 | -5 | 0.452 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.25 | 0.485 | air | asphere |
| 12 | -2.894 | 0.497 | 1.535 / 56.3 | element 6, asphere |
| 13 | 2.972 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.0269 | 2.3045E-01 | -2.0192E-01 | 1.8187E-01 | -8.9811E-02 | 3.6137E-03 | -2.0742E-02 |
| 2 | -50 | 3.5683E-03 | 5.7468E-02 | -1.9682E-01 | 3.8511E-01 | -5.6529E-01 | 3.206E-01 |
| 4 | -29.124 | 2.4945E-04 | 7.5135E-02 | 2.2311E-01 | -1.0121E+00 | 1.4225E+00 | -6.99E-01 |
| 5 | -18.905 | 7.7182E-03 | 1.2372E-01 | 2.845E-02 | -2.9303E-01 | 4.5837E-01 | -1.1412E-01 |
| 6 | -1 | -2.6138E-01 | -8.0617E-02 | 3.3398E-01 | -4.5841E-01 | 3.4949E-01 | 0 |
| 7 | 50 | -1.7831E-01 | -4.5225E-02 | 1.3308E-01 | -6.1735E-02 | 1.2068E-02 | 0 |
| 8 | 3.9837 | 5.1218E-02 | 8.1377E-02 | -1.9865E-01 | 2.9128E-01 | -1.8652E-01 | 4.6043E-02 |
| 9 | -0.74096 | 2.164E-02 | 7.3967E-03 | 1.967E-03 | 2.4672E-03 | 0 | 0 |
| 10 | 6.3639 | -1.7192E-02 | -1.6715E-02 | -3.8852E-03 | 4.2326E-03 | 0 | 0 |
| 11 | -18.034 | -1.3679E-01 | 1.4545E-01 | -1.3807E-01 | 6.8686E-02 | -1.4829E-02 | 1.0371E-03 |
| 12 | -0.76525 | -1.8036E-02 | -2.5829E-02 | 1.2258E-02 | -7.2597E-04 | -1.2306E-04 | -5.336E-07 |
| 13 | -4.1731 | -7.9447E-02 | 2.2245E-02 | -7.0744E-03 | 1.5907E-03 | -2.2217E-04 | 1.386E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.22 | mm | 0.0338 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 147.7 | mm | 1.18 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.36 | mm | 0.0509 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.11 | mm | 0.0569 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
