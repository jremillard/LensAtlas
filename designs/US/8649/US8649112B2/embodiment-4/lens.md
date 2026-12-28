# Miniature camera lens, 5 elements, 4.78 mm, f/2.75

- lens: US8649112B2/embodiment-4
- source: US8649112B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 2.75
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 4.78 mm at f/2.75, with a half field of
30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.272 | air | stop |
| 2 | 1.36414 | 0.774 | 1.544 / 55.9 | element 1, asphere |
| 3 | 18.5716 | 0.07 | air | asphere |
| 4 | -4.2322 | 0.278 | 1.64 / 23.3 | element 2, asphere |
| 5 | 7.3178 | 0.295 | air | asphere |
| 6 | 2.89263 | 0.269 | 1.64 / 23.3 | element 3, asphere |
| 7 | 5.0429 | 0.563 | air | asphere |
| 8 | -0.62703 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.88497 | 0.05 | air | asphere |
| 10 | 5.5428 | 1 | 1.53 / 55.8 | element 5, asphere |
| 11 | -93.1532 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.934 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0377681 | -9.07342E-03 | -2.85062E-02 | 3.88389E-03 | -1.18224E-02 | -5.08203E-02 | 0 | 0 |
| 3 | 0 | -7.69384E-02 | -2.16233E-02 | -3.13744E-02 | -2.02184E-02 | 3.89107E-03 | 0 | 0 |
| 4 | -1 | 9.34604E-02 | 6.00407E-02 | 1.05108E-02 | -6.98909E-02 | 4.0442E-02 | 0 | 0 |
| 5 | -38.3556 | 1.00413E-01 | 2.34587E-01 | -2.12425E-01 | 2.68507E-01 | 6.04582E-02 | 0 | 0 |
| 6 | -7.9606 | -1.63571E-01 | -1.05446E-01 | -2.96875E-02 | -1.36952E-02 | -3.2954E-02 | 2.24195E-03 | -7.25213E-04 |
| 7 | -37.2155 | -7.8346E-02 | -8.09147E-02 | -5.84695E-03 | 1.34653E-02 | 3.08492E-02 | 0 | 0 |
| 8 | -1.30673 | 2.85795E-01 | -8.37819E-02 | -1.99879E-02 | 1.52627E-02 | 4.13375E-03 | 0 | 0 |
| 9 | -1.32937 | 1.63171E-01 | -6.76477E-03 | -1.01206E-02 | -5.9958E-03 | 1.41318E-03 | 0 | 0 |
| 10 | -90.1962 | -8.51898E-02 | 9.97623E-03 | -1.42321E-03 | 2.77125E-04 | 9.56106E-06 | 0 | 0 |
| 11 | 0 | -3.86267E-02 | -1.72396E-03 | -3.99538E-04 | 2.37944E-04 | -3.50921E-05 | -5.58646E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.15 | mm | 0.0332 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.11 | mm | 0.0809 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.91 | mm | 0.0793 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
