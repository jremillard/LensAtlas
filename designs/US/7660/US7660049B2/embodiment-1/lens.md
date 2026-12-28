# Miniature camera lens, 4 elements, 3.8 mm, f/2.8

- lens: US7660049B2/embodiment-1
- source: US7660049B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.8 mm at f/2.8, with
a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.8713 | 0.5 | 1.53 / 55.8 | element 1, asphere |
| 2 | -100 | 0.07 | air | asphere |
| 3 | infinity | 0.531 | air | stop |
| 4 | 1.95423 | 1.7 | 1.543 / 60.3 | element 2, asphere |
| 5 | -1.42028 | 0.297 | air | asphere |
| 6 | -0.62629 | 0.747 | 1.583 / 30.2 | element 3, asphere |
| 7 | -2.63628 | 0.143 | air | asphere |
| 8 | 1.59982 | 1.321 | 1.53 / 55.8 | element 4, asphere |
| 9 | 4.452 | 0.2 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.46 | 1.517 / 64.1 |  |
| 13 | infinity | 0.534 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.00272 | -6.10332E-02 | 3.2304E-02 | -5.13282E-02 | 6.18713E-02 | -1.37529E-02 | -1.68608E-02 |
| 2 | -250 | -1.09537E-01 | 3.17358E-02 | 3.30506E-02 | -4.09328E-02 | -5.30121E-05 | 0 |
| 4 | -0.613815 | -6.58492E-02 | 2.83702E-02 | -3.30825E-02 | 8.67344E-03 | -9.79206E-04 | 0 |
| 5 | -0.506517 | 4.28702E-02 | -2.62576E-02 | 3.00165E-03 | 4.77652E-03 | -1.34567E-03 | 0 |
| 6 | -2.06646 | 4.61575E-02 | -2.32015E-02 | -3.31102E-03 | 1.34839E-02 | -3.40218E-03 | 0 |
| 7 | 0.650119 | 8.95925E-02 | -1.26279E-03 | -6.38942E-04 | 6.42693E-04 | -9.3118E-05 | 0 |
| 8 | -6.75145 | -2.31574E-02 | -5.40945E-03 | 6.21351E-04 | 3.30465E-04 | -1.03742E-04 | 0 |
| 9 | 2.81722 | -1.28213E-02 | -1.23486E-02 | 3.4521E-03 | -4.30096E-04 | 1.54635E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.4 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.06 | mm | 0.0325 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
