# Miniature camera lens, 3 elements, 3.86 mm, f/2.07

- lens: US8582219B2/table-7
- source: US8582219B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.07
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 3.86 mm at f/2.07, with a
half field of 31.4 degrees.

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
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | -75.5858 | 1.25 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.50238 | 0.857 | air | asphere |
| 4 | -0.66929 | 0.544 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.57834 | 0.05 | air | asphere |
| 6 | 1.38201 | 1.299 | 1.514 / 56.8 | element 3, asphere |
| 7 | 4.9711 | 1 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.881 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -6.99528E-02 | -2.16016E-02 | -4.80939E-02 | 4.96613E-02 | -4.59866E-02 | 1.1672E-02 | 0 |
| 3 | -0.706053 | -3.09215E-02 | 5.72119E-03 | -1.48856E-02 | 6.9134E-03 | 1.11498E-03 | -3.63634E-03 | 1.10122E-03 |
| 4 | -2.20796 | 3.13624E-02 | 3.78895E-02 | -1.68353E-02 | 4.29283E-03 | -5.95534E-04 | 2.60397E-05 | -2.83545E-07 |
| 5 | -3.84662 | -9.18698E-04 | 3.22287E-02 | -9.25653E-03 | -7.72659E-04 | 1.12224E-03 | -1.78369E-04 | 3.27561E-07 |
| 6 | -6.2074 | 2.33477E-02 | -6.22117E-03 | -1.33701E-04 | 2.54401E-04 | -6.16812E-05 | 1.2345E-05 | -2.38161E-06 |
| 7 | 2.85888 | 2.4146E-02 | -6.97905E-03 | 4.97141E-05 | -1.28197E-04 | 1.31985E-04 | -3.44305E-05 | 2.77393E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
