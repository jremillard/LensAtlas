# Miniature camera lens, 5 elements, 3.19 mm, f/2.35

- lens: US8743479B2/embodiment-2
- source: US8743479B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.35
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.19 mm at f/2.35, with a
half field of 34.9 degrees.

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
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.188 | air | stop |
| 2 | 1.27773 | 0.395 | 1.569 / 71.3 | element 1, asphere |
| 3 | 3.8361 | 0.313 | air | asphere |
| 4 | 7.5472 | 0.241 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.23227 | 0.07 | air | asphere |
| 6 | 15.1445 | 0.513 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.57147 | 0.284 | air | asphere |
| 8 | -0.87122 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.88434 | 0.038 | air | asphere |
| 10 | 9.9559 | 0.787 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.25704 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0790471 | 1.12475E-02 | 7.19942E-02 | -2.2067E-01 | 6.06383E-01 | -5.99589E-01 | 2.4718E-02 | 0 |
| 3 | -1 | -2.09222E-02 | 5.55385E-02 | -2.3593E-01 | 2.09463E-01 | 2.86046E-01 | -1.35362E+00 | 0 |
| 4 | 1.53756 | -4.46192E-01 | 2.19461E-01 | -1.16058E+00 | 1.301E+00 | 1.39589E-02 | -2.03336E+00 | 0 |
| 5 | -4.68073 | -3.64959E-01 | 2.8586E-01 | -4.17818E-01 | 1.43313E-01 | 8.59301E-02 | -6.91974E-02 | 0 |
| 6 | 3 | -1.17083E-01 | 6.91015E-02 | 5.31437E-01 | -2.90983E-01 | -1.70702E+00 | 3.07517E+00 | -1.62961E+00 |
| 7 | 0.774462 | -2.59135E-02 | 4.76826E-02 | 7.18804E-02 | 5.28158E-01 | -6.29406E-01 | 2.00135E-01 | 0 |
| 8 | -1.69321 | 4.28995E-01 | -9.08329E-01 | 1.08198E+00 | -8.47266E-01 | 2.26229E-01 | 1.36215E-01 | -2.39688E-01 |
| 9 | -0.707472 | 4.97011E-01 | -4.83916E-01 | 1.73467E-01 | 1.68004E-01 | -1.05813E-01 | -1.12473E-01 | 9.40263E-02 |
| 10 | -0.897299 | -3.68817E-01 | 1.1785E-01 | -8.48597E-02 | 4.35395E-02 | 1.17419E-03 | -1.33819E-02 | 1.21652E-02 |
| 11 | -9.27057 | -1.20011E-01 | 5.45345E-02 | -2.49726E-02 | 6.79218E-03 | -1.06902E-03 | 7.23327E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.04 | mm | 0.0403 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.63 | mm | 0.109 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.78 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
