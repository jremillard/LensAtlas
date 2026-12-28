# Wide-angle lens, 6 elements, 3.24 mm, f/1.92

- lens: US10036873B2/embodiment-4
- source: US10036873B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 1.92
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.24 mm at f/1.92, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.71 | 0.451 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.145 | 0.03 | air | asphere |
| 3 | 2.024 | 0.25 | 1.666 / 20.3 | element 2, asphere |
| 4 | 1.426 | 0.181 | air | asphere |
| 5 | infinity | 0.146 | air | stop |
| 6 | 27.33 | 0.475 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.26 | 0.04 | air | asphere |
| 8 | 4.944 | 0.3 | 1.666 / 20.3 | element 4, asphere |
| 9 | 3.241 | 0.664 | air | asphere |
| 10 | -1.68 | 0.606 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.685 | 0.119 | air | asphere |
| 12 | 3.968 | 0.35 | 1.552 / 49 | element 6, asphere |
| 13 | 0.727 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 2.295E-02 | -1.3738E-02 | 8.128E-03 | -3.4922E-03 | 6.6949E-04 | 0 | 0 |
| 2 | -38.95 | 2.954E-02 | -3.3682E-02 | 2.4616E-02 | -1.0135E-02 | 1.9634E-03 | 0 | 0 |
| 3 | -8.8674 | -4.8049E-02 | -2.3685E-02 | -1.7319E-01 | 2.4791E-01 | -8.7405E-02 | 0 | 0 |
| 4 | -5.6547 | -1.5726E-01 | 1.593E-01 | -4.3446E-01 | 4.5538E-01 | -5.6403E-02 | 0 | 0 |
| 6 | -19.251 | -1.1437E-02 | -1.1335E-01 | 4.1491E-02 | -3.1401E-01 | 5.8293E-01 | -2.3905E-01 | 0 |
| 7 | -0.1385 | -1.6409E-01 | 2.3158E-01 | -3.5967E-01 | -2.7351E-02 | 5.0972E-01 | -3.2962E-01 | 0 |
| 8 | -2.6269 | -2.3629E-01 | 3.3386E-01 | -6.0069E-01 | 6.8084E-01 | -3.1733E-01 | 2.6698E-02 | 0 |
| 9 | -72.683 | 1.1807E-01 | -5.0217E-01 | 1.0383E+00 | -1.442E+00 | 1.2482E+00 | -5.9008E-01 | 1.158E-01 |
| 10 | -1.1707 | -1.6281E-01 | 5.4843E-01 | -1.5123E+00 | 2.2544E+00 | -1.839E+00 | 7.7816E-01 | -1.3144E-01 |
| 11 | -3.9434 | -3.4277E-01 | 5.546E-01 | -7.7418E-01 | 6.4144E-01 | -2.757E-01 | 5.9387E-02 | -5.2183E-03 |
| 12 | -25.396 | -3.6444E-02 | -6.5568E-02 | 6.1009E-02 | -2.5103E-02 | 5.4661E-03 | -6.0079E-04 | 2.6141E-05 |
| 13 | -5.4117 | -6.5469E-02 | 1.7098E-02 | -2.7935E-03 | 4.6535E-05 | 5.6162E-05 | -9.4386E-06 | 5.2526E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.42 | mm | 0.0434 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.71 | mm | 0.0697 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.2 | mm | 0.122 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
