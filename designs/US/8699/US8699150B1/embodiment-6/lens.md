# Wide-angle lens, 5 elements, 1.12 mm, f/3.05

- lens: US8699150B1/embodiment-6
- source: US8699150B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.12
- f_number: 3.05
- half_field_deg: 93
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.12 mm at f/3.05, with a
half field of 93 degrees.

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
- Half field: 93.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.52 | 0.676 | 1.542 / 62.9 | element 1, asphere |
| 2 | 0.882 | 1.479 | air | asphere |
| 3 | -4.336 | 1.123 | 1.65 / 21.4 | element 2, asphere |
| 4 | -2.471 | 0.604 | air | asphere |
| 5 | infinity | 0.244 | air | stop |
| 6 | 3.446 | 1.292 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.858 | 0.097 | air | asphere |
| 8 | -1.288 | 0.525 | 1.633 / 23.4 | element 4, asphere |
| 9 | 4.651 | 0.103 | air | asphere |
| 10 | -2.725 | 1.015 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.14 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 1.368 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -90 | 8.5577E-04 | 1.3485E-05 | -3.1136E-10 | 0 | 0 |
| 2 | -0.68414 | -1.3313E-01 | 5.1249E-02 | -2.2369E-02 | 0 | 0 |
| 3 | -15.955 | -8.0117E-02 | 1.7131E-02 | 8.4255E-03 | -3.4391E-03 | 0 |
| 4 | -8.4773 | -6.9567E-02 | 5.687E-02 | -2.1411E-02 | 2.1162E-03 | 0 |
| 6 | -75.268 | 2.4258E-01 | -5.0229E-01 | 6.7375E-01 | -3.0405E-01 | -4.4773E-07 |
| 7 | -5.1478 | -4.9406E-01 | 7.0498E-01 | -7.4857E-01 | 3.7206E-01 | 0 |
| 8 | -9.5569 | -6.9637E-01 | 7.9094E-01 | -8.0455E-01 | 5.7792E-01 | -1.491E-01 |
| 9 | 8.7191 | -1.6546E-01 | 1.5494E-01 | -1.0524E-01 | 3.5987E-02 | -5.624E-03 |
| 10 | -80.506 | 1.5605E-01 | -7.3179E-02 | 1.4619E-02 | 1.1129E-03 | -1.0167E-03 |
| 11 | -2.861 | 8.4597E-03 | -1.1474E-02 | 3.7886E-02 | -1.6067E-02 | 1.889E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.12 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.15 | mm | 0.0572 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.54 | mm | 0.0123 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
