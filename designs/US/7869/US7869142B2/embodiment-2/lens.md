# Miniature camera lens, 4 elements, 4.97 mm, f/2.8

- lens: US7869142B2/embodiment-2
- source: US7869142B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.97
- f_number: 2.8
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 4.97 mm at f/2.8, with
a half field of 30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.166 | air | stop |
| 2 | 2 | 0.76 | 1.623 / 58.2 | element 1, asphere |
| 3 | 20.4664 | 0.139 | air | asphere |
| 4 | 100 | 0.55 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.9779 | 0.794 | air | asphere |
| 6 | -3.1682 | 0.633 | 1.53 / 55.8 | element 3, asphere |
| 7 | -3.6044 | 0.07 | air | asphere |
| 8 | 2.16543 | 1.037 | 1.53 / 55.8 | element 4, asphere |
| 9 | 2.00139 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.3 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.176955 | 2.13829E-03 | 4.07278E-03 | -7.67581E-03 | 5.76963E-03 | 0 |
| 3 | 0 | -1.42959E-02 | -1.03469E-03 | -1.07787E-02 | 2.76449E-02 | 0 |
| 4 | 0 | -8.4304E-03 | -2.20983E-02 | 2.10281E-02 | 2.39209E-02 | -7.7664E-03 |
| 5 | 3.89792 | 3.32629E-02 | -3.23436E-02 | 3.88824E-02 | -1.57306E-02 | 7.42016E-03 |
| 6 | -40.4977 | 3.36439E-02 | -4.2883E-02 | 2.05715E-02 | -5.71321E-03 | -1.57644E-03 |
| 7 | 0.275125 | -1.02319E-02 | 2.00185E-02 | -4.97769E-03 | -6.68014E-04 | 0 |
| 8 | -13.2393 | -7.70966E-02 | 1.54346E-02 | 3.48639E-05 | -8.80881E-04 | 9.71317E-05 |
| 9 | -6.65353 | -4.78872E-02 | 8.9269E-03 | -1.67952E-03 | 1.56288E-04 | -7.12682E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.97 | mm | 0.0199 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -99.33 | mm | 0.795 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 41.9 | mm | 0.335 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 9, K. The table gives -66.5353, and this file uses -6.65353 (another
  power of ten). Of all changes of one number it makes the picture sharpest: the blur on the axis is
  about 9 times smaller, and over the field about 13 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
