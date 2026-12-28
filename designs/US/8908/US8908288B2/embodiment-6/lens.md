# Miniature camera lens, 5 elements, 1.57 mm, f/1.98

- lens: US8908288B2/embodiment-6
- source: US8908288B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: 1.98
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.57 mm at f/1.98, with a
half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.98 | 0.222 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.72 | 0.065 | air | asphere |
| 3 | infinity | -0.033 | air | stop |
| 4 | 1.697 | 0.369 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.172 | 0.21 | air | asphere |
| 6 | -2.182 | 0.22 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.608 | 0.056 | air | asphere |
| 8 | -2.641 | 0.573 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.509 | 0.03 | air | asphere |
| 10 | 0.735 | 0.281 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.388 | 0.45 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.112 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -7.6783E-02 | 9.4839E-01 | -4.3768E+00 | 1.3954E+01 | -1.3608E+01 | 0 | 0 |
| 2 | 3 | 5.453E-01 | -1.4502E+00 | 2.0359E+01 | -1.1635E+02 | 4.0141E+02 | 0 | 0 |
| 4 | 1.2855 | 3.4767E-01 | -2.1323E+00 | 7.5543E+00 | -2.3521E+00 | 0 | 0 | 0 |
| 5 | -8.1536 | -1.1971E+00 | 1.101E+00 | -1.305E+01 | 4.098E+01 | 0 | 0 | 0 |
| 6 | -5.1248 | -3.0167E+00 | 3.0645E+00 | -3.755E+01 | 2.3477E+02 | -3.5785E+02 | 0 | 0 |
| 7 | -50 | -1.0824E+00 | 1.8281E+00 | -1.6457E+00 | 0 | 0 | 0 | 0 |
| 8 | 11.859 | 7.0428E-01 | -3.1481E+00 | 1.5095E+01 | -5.076E+01 | 1.1348E+02 | -1.4168E+02 | 7.5345E+01 |
| 9 | -2.0454 | -4.513E-01 | -2.2488E-01 | 2.7271E+00 | -4.7483E+00 | 2.664E+00 | 1.4039E+01 | -1.6781E+01 |
| 10 | -1.949 | -1.3147E+00 | 2.5827E+00 | -3.7102E+00 | 3.6694E+00 | -2.3282E+00 | 8.5428E-01 | -1.371E-01 |
| 11 | -2.739 | -7.4894E-01 | 1.4663E+00 | -2.0608E+00 | 1.8757E+00 | -1.0529E+00 | 3.2517E-01 | -4.1748E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.35 | mm | 0.107 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.06 | mm | 0.00848 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
