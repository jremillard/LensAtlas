# Miniature camera lens, 4 elements, 3.52 mm, f/3.1

- lens: US8358473B2/table-16
- source: US8358473B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 3.1
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.52 mm at f/3.1, with a half field of
30.1 degrees.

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
| 1 | infinity | 0.03 | air | stop |
| 2 | 1.26904 | 0.542 | 1.544 / 55.9 | element 1, asphere |
| 3 | -17.6549 | 0.043 | air | asphere |
| 4 | 4.209 | 0.262 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.33807 | 0.827 | air | asphere |
| 6 | -1.15626 | 0.462 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.16064 | 0.073 | air | asphere |
| 8 | 1.90735 | 0.848 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.74055 | 0.6 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.108487 | 1.23667E-02 | 5.02354E-02 | -4.22649E-02 | 7.55568E-02 | 0 | 0 |
| 3 | 10.916 | 1.25563E-01 | -1.68618E-01 | 3.35539E-01 | -5.01309E-01 | 0 | 0 |
| 4 | -68.6181 | 7.81655E-02 | -3.71282E-01 | 6.82379E-01 | -9.28099E-01 | 0 | 0 |
| 5 | 1.39208 | -1.66858E-01 | 2.9266E-02 | -1.12341E-01 | 1.12411E-01 | -1.99796E-01 | 0 |
| 6 | -6.63866 | -3.91677E-01 | 1.06669E-01 | -1.50341E-01 | 1.25524E-01 | 6.54579E-02 | 0 |
| 7 | -0.02 | -1.67689E-01 | 2.93687E-01 | -3.05916E-01 | 1.95476E-01 | 0 | 0 |
| 8 | -17.3669 | -1.13032E-01 | 7.95613E-02 | -2.31699E-02 | 8.97848E-04 | 7.81834E-04 | -1.049E-04 |
| 9 | -2.97618 | -1.61659E-01 | 6.88713E-02 | -2.41566E-02 | 6.01285E-03 | -1.00775E-03 | 7.84643E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.21 | mm | 0.0257 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.57 | mm | 0.125 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 48.28 | mm | 0.386 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
