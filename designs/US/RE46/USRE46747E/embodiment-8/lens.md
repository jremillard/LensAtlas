# Miniature camera lens, 5 elements, 2.94 mm, f/2.46

- lens: USRE46747E/embodiment-8
- source: USRE46747E
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.46
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.94 mm at f/2.46, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.148 | air | stop |
| 2 | 1.07008 | 0.449 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.3885 | 0.03 | air | asphere |
| 4 | infinity | 0.03 | air |  |
| 5 | 84.6527 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 6 | 3.2775 | 0.219 | air | asphere |
| 7 | 6.451 | 0.256 | 1.544 / 55.9 | element 3, asphere |
| 8 | 6.8458 | 0.337 | air | asphere |
| 9 | -2.56874 | 0.282 | 1.64 / 23.3 | element 4, asphere |
| 10 | -3.7654 | 0.047 | air | asphere |
| 11 | 1.23803 | 0.593 | 1.544 / 55.9 | element 5, asphere |
| 12 | 1.05373 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.516 / 64.1 |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.125115 | -3.24904E-02 | 8.31961E-02 | -9.69593E-01 | 1.70029E+00 | -1.95301E+00 | -1.40784E+00 | 0 |
| 3 | 14.3813 | -3.46578E-01 | 8.25956E-01 | -2.88251E+00 | 1.72981E+00 | 8.05134E+00 | -1.02407E+01 | 0 |
| 5 | -90 | -2.71748E-01 | 1.45537E+00 | -2.81983E+00 | -9.98196E-01 | 1.77489E+01 | -1.73755E+01 | 0 |
| 6 | -90 | 2.01805E-01 | 3.91515E-01 | -7.55601E-01 | 5.89497E+00 | -2.12222E+01 | 3.13853E+01 | 0 |
| 7 | -16.2971 | -5.12661E-01 | -2.1839E-01 | 2.80932E+00 | -8.73332E+00 | 1.29551E+00 | 3.83345E+01 | -5.539E+01 |
| 8 | -100 | -2.44016E-01 | -8.7837E-01 | 2.90423E+00 | -5.3189E+00 | 4.94594E+00 | -9.45588E-01 | 0 |
| 9 | -90 | 3.33352E-01 | -1.51045E+00 | 4.50617E+00 | -1.73903E+01 | 3.7307E+01 | -4.09507E+01 | 1.77252E+01 |
| 10 | -20.7918 | -1.26866E-01 | 1.52241E+00 | -5.54351E+00 | 8.99824E+00 | -8.05875E+00 | 3.84242E+00 | -7.5472E-01 |
| 11 | -21.3912 | -4.00253E-01 | 2.66439E-01 | -6.98977E-02 | 1.61916E-03 | 3.70311E-03 | -8.23655E-04 | 3.85845E-05 |
| 12 | -7.6874 | -2.16002E-01 | 1.10894E-01 | -3.63247E-02 | 4.7295E-03 | 9.41363E-05 | -4.20686E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 167.33 | mm | 1.34 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.91 | mm | 0.111 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 97.18 | mm | 0.777 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
