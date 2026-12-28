# Miniature camera lens, 5 elements, 3.73 mm, f/2.08

- lens: US8854746B2/embodiment-1
- source: US8854746B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.08
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm at f/2.08, with a
half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 1.844 | 0.635 | 1.544 / 55.9 | element 1, asphere |
| 3 | -24.259 | 0.161 | air | asphere |
| 4 | -6.882 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.667 | 0.203 | air | asphere |
| 6 | 3.807 | 0.547 | 1.535 / 55.7 | element 3, asphere |
| 7 | -22.564 | 0.447 | air | asphere |
| 8 | -1.578 | 0.371 | 1.614 / 25.6 | element 4, asphere |
| 9 | -1.364 | 0.154 | air | asphere |
| 10 | 3.834 | 0.99 | 1.64 / 23.3 | element 5, asphere |
| 11 | 1.519 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.4121 | 1.2093E-01 | -8.4032E-02 | 1.0925E-01 | -1.8041E-01 | 1.7662E-01 | -8.4454E-02 | 0 |
| 3 | -90 | -1.3185E-02 | 2.192E-02 | -7.7627E-02 | 6.6639E-02 | -1.3382E-01 | 7.0479E-02 | 0 |
| 4 | -9.1845 | -6.5661E-02 | 2.216E-01 | -4.3882E-01 | 4.8761E-01 | -4.5115E-01 | 2.0069E-01 | 0 |
| 5 | 15.146 | -1.7547E-01 | 3.6264E-01 | -6.1553E-01 | 6.2209E-01 | -4.0012E-01 | 1.2886E-01 | 0 |
| 6 | -58.887 | -5.8649E-02 | -1.0726E-01 | 1.5177E-01 | -1.767E-01 | 7.7825E-02 | 0 | 0 |
| 7 | 20 | -5.2885E-02 | -9.1217E-02 | 6.6376E-02 | -2.9937E-02 | 8.1273E-04 | 0 | 0 |
| 8 | -17.605 | -3.9298E-01 | 7.3642E-01 | -1.5232E+00 | 1.6491E+00 | -8.4285E-01 | 1.6342E-01 | 0 |
| 9 | -8.8958 | -5.1236E-01 | 8.1986E-01 | -1.1583E+00 | 9.6605E-01 | -3.9797E-01 | 6.5946E-02 | 0 |
| 10 | -1.3912 | -3.8394E-01 | 4.1315E-01 | -4.6517E-01 | 3.8632E-01 | -1.9843E-01 | 5.3782E-02 | -5.767E-03 |
| 11 | -7.9626 | -7.2477E-02 | 2.6529E-02 | -8.5693E-03 | 1.9673E-03 | -3.3717E-04 | 3.4763E-05 | -1.4739E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.75 | mm | 0.038 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.13 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.86 | mm | 0.0789 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.72 | mm | 0.0378 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
