# Miniature camera lens, 4 elements, 3.9 mm, f/2.8

- lens: US8358473B2/table-4
- source: US8358473B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.8
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.9 mm at f/2.8, with a half field of
30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.25263 | 0.545 | 1.544 / 55.9 | element 1, asphere |
| 2 | -802.4386 | 0.04 | air | asphere |
| 3 | infinity | 0.009 | air | stop |
| 4 | 3.5812 | 0.244 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.29149 | 0.912 | air | asphere |
| 6 | -1.17849 | 0.474 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.18598 | 0.208 | air | asphere |
| 8 | 2.26239 | 0.822 | 1.535 / 56.3 | element 4, asphere |
| 9 | 2.05288 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.11263 | 1.40822E-02 | 4.63013E-02 | -5.44994E-02 | 1.24001E-01 | 0 | 0 |
| 2 | -90 | 1.1598E-01 | -1.90874E-01 | 4.08106E-01 | -4.23253E-01 | 0 | 0 |
| 4 | -47.4807 | 8.98965E-02 | -3.59422E-01 | 6.43161E-01 | -8.33351E-01 | 0 | 0 |
| 5 | 1.35881 | -1.52792E-01 | 4.4504E-02 | -1.1816E-01 | 1.02575E-01 | -3.12074E-01 | 0 |
| 6 | -4.99634 | -4.18192E-01 | 8.2473E-02 | -1.43683E-01 | 1.85547E-01 | 1.19482E-01 | 0 |
| 7 | -0.02 | -2.05978E-01 | 2.81896E-01 | -3.08773E-01 | 1.94282E-01 | 0 | 0 |
| 8 | -21.2128 | -1.19587E-01 | 7.94066E-02 | -2.30659E-02 | 9.42736E-04 | 7.87833E-04 | -1.07245E-04 |
| 9 | -1.38235 | -1.71564E-01 | 6.79844E-02 | -2.39703E-02 | 6.05816E-03 | -1.00568E-03 | 7.74255E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.1 | mm | 0.129 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 113.05 | mm | 0.904 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
