# Miniature camera lens, 3 elements, 3.9 mm, f/2.8

- lens: US8570667B2/table-19
- source: US8570667B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.8
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 3.9 mm at f/2.8, with a
half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.18 | air | stop |
| 2 | -23.5705 | 1.054 | 1.535 / 56.3 | element 1, asphere |
| 3 | -1.41279 | 0.799 | air | asphere |
| 4 | -0.51122 | 0.358 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.9219 | 0.297 | air | asphere |
| 6 | 2.69491 | 0.878 | 1.535 / 56.3 | element 3, asphere |
| 7 | -7.4133 | 1.3 | air | asphere |
| 8 | infinity | 0.6 | 1.517 / 64.2 |  |
| 9 | infinity | 1.082 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -7.89563E-02 | -6.86485E-02 | 1.70711E-02 | 1.19154E-02 | -1.82185E-01 | 1.14336E-01 | 0 |
| 3 | -0.509043 | -4.54989E-02 | -9.16921E-03 | -6.81678E-03 | 1.33255E-02 | -7.60595E-03 | 8.94361E-04 | 2.27494E-04 |
| 4 | -1.59522 | 7.08526E-03 | 5.7029E-02 | -7.07734E-03 | 2.20059E-03 | -1.30507E-03 | 6.48371E-05 | 0 |
| 5 | -2.76113 | -9.22264E-03 | 2.58584E-02 | -4.60328E-03 | -1.11016E-03 | 2.62634E-04 | 1.34004E-04 | 0 |
| 6 | -8.54483 | -8.30574E-03 | 4.59439E-03 | -1.67776E-03 | 7.37078E-05 | -4.45318E-06 | -2.43998E-06 | 0 |
| 7 | -1 | 2.64027E-02 | -1.03159E-03 | -5.67072E-04 | -1.54102E-04 | 4.01086E-05 | -2.36138E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
