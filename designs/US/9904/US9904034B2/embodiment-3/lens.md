# Miniature camera lens, 4 elements, 2.47 mm, f/1.9

- lens: US9904034B2/embodiment-3
- source: US9904034B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.47
- f_number: 1.9
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 2.47 mm at f/1.9, with a half field of 38.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.147 | 0.382 | 1.544 / 56 | element 1, asphere |
| 2 | 3.547 | 0.107 | air | asphere |
| 3 | infinity | 0.252 | air | stop |
| 4 | -1.67 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | -2.32 | 0.408 | air | asphere |
| 6 | -3.226 | 0.526 | 1.544 / 56 | element 3, asphere |
| 7 | -0.916 | 0.1 | air | asphere |
| 8 | 4.814 | 0.652 | 1.607 / 26.6 | element 4, asphere |
| 9 | 1.168 | 0.369 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2718 | 6.1673E-02 | 2.5711E-01 | -2.2368E-01 | 9.456E-02 | 9.8382E-01 | 0 | 0 |
| 2 | -68.242 | 2.7534E-01 | -3.9659E-01 | 8.9401E-01 | -3.162E-01 | -1.0654E+00 | 0 | 0 |
| 4 | -2.0495 | -9.8943E-02 | -1.7631E-01 | -5.4891E-01 | 2.4038E+00 | -6.0692E+00 | 0 | 0 |
| 5 | -2.295 | 6.7612E-02 | -1.0368E-01 | -1.7195E-01 | 1.6775E+00 | -4.7409E+00 | 4.4019E+00 | 0 |
| 6 | 6.2676 | 8.7523E-02 | -1.786E-01 | 1.7397E-01 | -4.3974E-02 | -1.1049E-02 | -2.2318E-02 | 0 |
| 7 | -1.1497 | 1.7602E-01 | -3.3152E-01 | 3.3316E-01 | -2.2071E-01 | 1.8278E-01 | -9.2402E-02 | 1.4922E-02 |
| 8 | -90 | -1.016E-03 | -1.4806E-01 | 2.2228E-01 | -1.5172E-01 | 5.6411E-02 | -1.0921E-02 | 8.4893E-04 |
| 9 | -6.7673 | -5.7649E-02 | 3.1456E-02 | -3.1985E-02 | 2.6042E-02 | -1.1909E-02 | 2.6827E-03 | -2.3374E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.47 | mm | 0.00988 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.29 | mm | 0.0823 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.72 | mm | 0.0218 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
