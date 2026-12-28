# Miniature camera lens, 3 elements, 4.23 mm, f/2.85

- lens: US8570667B2/table-10
- source: US8570667B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.85
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 4.23 mm at f/2.85, with a
half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.11 | air | stop |
| 2 | -45.6621 | 1.375 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.62392 | 0.887 | air | asphere |
| 4 | -0.50234 | 0.374 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.02072 | 0.099 | air | asphere |
| 6 | 2.04691 | 1.119 | 1.535 / 56.3 | element 3, asphere |
| 7 | -5.6815 | 1.4 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 1.496 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -3.43763E-02 | -1.0352E-01 | 2.75882E-01 | -3.57807E-01 | -3.76931E-03 | 2.00702E-01 | 0 |
| 3 | -0.611697 | -1.9991E-02 | -9.93063E-03 | 7.3164E-03 | -7.82644E-04 | 2.90388E-03 | -5.67984E-03 | 1.49959E-03 |
| 4 | -1.73835 | -3.74805E-02 | 3.66598E-02 | -2.87157E-03 | 8.35289E-03 | -9.0003E-03 | 1.52213E-03 | 0 |
| 5 | -2.92879 | -1.79518E-02 | 1.12699E-02 | -3.26537E-03 | 7.87304E-05 | 3.70979E-04 | -1.27107E-04 | 0 |
| 6 | -13.3744 | 1.16914E-02 | -1.24783E-03 | -5.52637E-04 | -4.52673E-05 | 2.18679E-05 | -4.58971E-06 | 0 |
| 7 | 0 | 4.3967E-02 | -3.76322E-03 | -2.88767E-04 | -1.73528E-04 | 5.16911E-05 | -3.86435E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.13 | mm | 0.017 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
