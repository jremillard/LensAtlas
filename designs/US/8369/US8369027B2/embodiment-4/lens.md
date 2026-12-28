# Miniature camera lens, 5 elements, 3.27 mm, f/2.8

- lens: US8369027B2/embodiment-4
- source: US8369027B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.8
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.27 mm at f/2.8, with a
half field of 34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 1.97521 | 0.403 | 1.543 / 56.5 | element 1, asphere |
| 3 | -3.6051 | 0.1 | air | asphere |
| 4 | -25 | 0.263 | 1.634 / 23.8 | element 2, asphere |
| 5 | 6.1718 | 0.478 | air | asphere |
| 6 | -1.6739 | 0.25 | 1.583 / 30.2 | element 3, asphere |
| 7 | 8.1873 | 0.13 | air | asphere |
| 8 | 57.1197 | 0.775 | 1.543 / 56.5 | element 4, asphere |
| 9 | -0.51831 | 0.05 | air | asphere |
| 10 | 7.5758 | 0.271 | 1.543 / 56.5 | element 5, asphere |
| 11 | 0.58195 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -17.2305 | 1.30523E-01 | -6.4299E-01 | 1.23378E-01 | -3.48763E-01 | -8.94099E-01 | 1.04242E+00 | -2.15783E-02 |
| 3 | -30.8188 | -4.38557E-01 | 4.18031E-01 | -1.1931E+00 | 1.66047E+00 | -1.97396E+00 | 1.49388E+00 | 1.3981E-06 |
| 4 | 39 | -2.36879E-01 | 1.20894E+00 | -2.25052E+00 | 3.09217E+00 | 1.41467E+00 | -4.51671E+00 | 1.37237E-06 |
| 5 | -5.77705 | -9.07114E-02 | 4.76609E-01 | 2.1679E-02 | -8.10168E-01 | 3.44439E+00 | -1.14527E+00 | 1.37274E-06 |
| 6 | 2.76316 | -5.10127E-01 | -1.79761E-01 | 1.47074E+00 | 1.63251E+00 | -1.91051E+00 | -6.67521E-03 | 0 |
| 7 | -38.9341 | -7.04396E-01 | 7.97928E-01 | -6.88474E-01 | 8.45855E-01 | -4.54501E-01 | 4.48958E-02 | 0 |
| 8 | 1.5 | -5.02171E-01 | 9.73442E-01 | -1.1772E+00 | 1.11279E+00 | -7.1254E-01 | 2.22768E-01 | -2.15543E-02 |
| 9 | -3.65923 | -3.85576E-01 | 5.24647E-01 | -4.30363E-01 | 4.01176E-01 | -2.27882E-01 | 3.4028E-02 | 6.48657E-03 |
| 10 | 0 | -5.315E-02 | 6.68137E-03 | 2.96752E-02 | -4.37037E-02 | 2.97681E-02 | -1.00171E-02 | 1.27368E-03 |
| 11 | -6.44925 | -1.48232E-01 | 1.07032E-01 | -6.55926E-02 | 2.57228E-02 | -5.5475E-03 | 4.62779E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.78 | mm | 0.0622 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.36 | mm | 0.0189 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.95 | mm | 0.0076 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.18 | mm | 0.00944 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
