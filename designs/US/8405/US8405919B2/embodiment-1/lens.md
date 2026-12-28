# Miniature camera lens, 4 elements, 3.04 mm, f/2.6

- lens: US8405919B2/embodiment-1
- source: US8405919B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.6
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.04 mm at f/2.6, with a half field
of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.23282 | 0.335 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.26197 | 0.445 | air | asphere |
| 4 | 1.8295 | 0.246 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.09213 | 0.446 | air | asphere |
| 6 | -1.04245 | 0.451 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.68044 | 0.05 | air | asphere |
| 8 | 2.11656 | 0.426 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.84564 | 0.6 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.410746 | 1.62539E-02 | -4.47049E-02 | 2.57125E-01 | -8.40867E-01 | 6.7493E-01 | 0 |
| 3 | -1.83483 | -2.30948E-02 | -9.88364E-02 | 9.0839E-02 | -3.81565E-01 | -1.66666E-01 | 0 |
| 4 | -0.873801 | -1.0482E-01 | -2.48981E-01 | -2.39736E-01 | 1.07657E-01 | 5.22231E-01 | -1.90354E+00 |
| 5 | 0.0211882 | -5.89221E-03 | -1.82667E-01 | -6.99122E-02 | 2.44723E-02 | 7.92992E-02 | 3.34232E-02 |
| 6 | -0.371259 | 1.70192E-01 | 1.15566E-01 | 2.17515E-01 | -1.78345E-01 | 1.9492E-02 | 0 |
| 7 | -3.08415 | -2.0922E-01 | 1.92173E-01 | 1.12763E-01 | -7.71113E-02 | -3.94624E-03 | 0 |
| 8 | -0.552846 | -1.81619E-01 | 7.68327E-02 | -1.95478E-02 | -9.07977E-04 | 1.63783E-03 | -3.51978E-04 |
| 9 | -7.02751 | -1.03346E-01 | 4.58082E-02 | -2.06972E-02 | 5.21553E-03 | -6.30917E-04 | -8.04728E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.14 | mm | 0.161 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
