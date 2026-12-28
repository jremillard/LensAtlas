# Miniature camera lens, 3 elements, 4.26 mm, f/2.8

- lens: US8570667B2/table-7
- source: US8570667B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.8
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 4.26 mm at f/2.8, with a
half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.321 | air | stop |
| 2 | -5.2001 | 1.029 | 1.522 / 52.2 | element 1, asphere |
| 3 | -1.2756 | 0.967 | air | asphere |
| 4 | -0.50797 | 0.345 | 1.632 / 23.4 | element 2, asphere |
| 5 | -1.02095 | 0.133 | air | asphere |
| 6 | 1.7998 | 1.352 | 1.53 / 55.8 | element 3, asphere |
| 7 | -13.054 | 1.3 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 1.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -8.30222E-02 | -1.38442E-01 | 1.3849E-01 | -6.39086E-02 | -5.54156E-01 | 6.03165E-01 | 0 |
| 3 | -0.47438 | -1.88304E-02 | -3.54292E-02 | 1.28641E-02 | 2.60823E-02 | -2.53983E-02 | -1.48256E-02 | 1.41078E-02 |
| 4 | -1.80465 | -1.88485E-02 | 5.61154E-02 | 2.05086E-03 | -6.30718E-03 | 1.14347E-03 | -4.55778E-05 | 0 |
| 5 | -2.89347 | -9.74934E-03 | 2.08438E-02 | -4.82199E-03 | 1.1879E-04 | 5.02639E-04 | -6.80252E-05 | 0 |
| 6 | -11.7986 | 1.66782E-02 | -6.93189E-04 | -7.12093E-04 | 4.52054E-05 | 1.62796E-05 | -2.00247E-06 | 0 |
| 7 | -1 | 4.11951E-02 | -2.63155E-03 | -4.19446E-04 | -1.20012E-04 | 4.67463E-05 | -3.65591E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
