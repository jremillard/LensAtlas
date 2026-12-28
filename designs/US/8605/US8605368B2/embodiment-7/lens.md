# Miniature camera lens, 5 elements, 2.85 mm, f/2.6

- lens: US8605368B2/embodiment-7
- source: US8605368B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.6
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.85 mm at f/2.6, with a
half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.035 | air | stop |
| 2 | 1.2111 | 0.604 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.4977 | 0.076 | air | asphere |
| 4 | -2.24098 | 0.16 | 1.65 / 21.4 | element 2, asphere |
| 5 | -5.94 | 0.225 | air | asphere |
| 6 | -1.41566 | 0.168 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.50488 | 0.151 | air | asphere |
| 8 | 5.7471 | 0.306 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.71789 | 0.369 | air | asphere |
| 10 | 1.21625 | 0.263 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.62804 | 0.49 | air | asphere |
| 12 | infinity | 0.147 | 1.517 / 64.2 |  |
| 13 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.47766 | 7.22592E-02 | 2.43614E-02 | -4.8389E-01 | 2.81667E-01 | 0 | 0 | 0 |
| 3 | -40.2775 | -2.92563E-01 | -1.26228E-01 | -1.85E-01 | 5.75392E-01 | 0 | 0 | 0 |
| 4 | 1 | -7.516E-02 | 1.41878E-01 | 2.40112E-01 | 0 | 0 | 0 | 0 |
| 5 | -90 | 5.04427E-02 | 2.21758E-01 | -2.34283E-02 | 0 | 0 | 0 | 0 |
| 6 | -1.61053 | -1.21739E-01 | 1.0519E-01 | 9.1745E-01 | -3.47781E-01 | 0 | 0 | 0 |
| 7 | 1 | -1.81685E-01 | 2.51187E-01 | 2.55834E-01 | 6.13777E-01 | 0 | 0 | 0 |
| 8 | -90 | 4.00059E-01 | -1.09268E+00 | 1.3904E+00 | -1.40769E+00 | 4.27138E-01 | 0 | 0 |
| 9 | -24.4437 | 4.52795E-01 | -3.64434E-01 | -3.81676E-03 | -2.03864E-01 | 4.55458E-01 | -2.75279E-01 | 5.194E-02 |
| 10 | -28.6495 | -4.92987E-01 | 4.01767E-01 | -1.59621E-01 | 3.88939E-02 | -6.60454E-03 | 4.79608E-04 | 0 |
| 11 | -6.88697 | -3.00141E-01 | 2.06573E-01 | -1.05375E-01 | 2.35738E-02 | -8.20237E-04 | -2.88419E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.63 | mm | 0.045 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.33 | mm | 0.0506 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.43 | mm | 0.0274 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.83 | mm | 0.0226 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
