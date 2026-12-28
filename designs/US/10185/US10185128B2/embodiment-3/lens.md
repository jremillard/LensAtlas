# Miniature camera lens, 5 elements, 2.95 mm, f/1.8

- lens: US10185128B2/embodiment-3
- source: US10185128B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 1.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.95 mm at f/1.8, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.271 | air | stop |
| 2 | 1.327 | 0.471 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.148 | 0.038 | air | asphere |
| 4 | 3.789 | 0.22 | 1.661 / 20.3 | element 2, asphere |
| 5 | 2.534 | 0.177 | air | asphere |
| 6 | infinity | 0.184 | air |  |
| 7 | 9.292 | 0.27 | 1.661 / 20.3 | element 3, asphere |
| 8 | 4.421 | 0.111 | air | asphere |
| 9 | -4.002 | 0.89 | 1.544 / 56 | element 4, asphere |
| 10 | -0.693 | 0.035 | air | asphere |
| 11 | -196.834 | 0.51 | 1.544 / 56 | element 5, asphere |
| 12 | 0.799 | 0.6 | air | asphere |
| 13 | infinity | 0.15 | 1.517 / 64.2 |  |
| 14 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.0925 | 1.8818E-01 | 1.4868E-01 | -1.0247E+00 | 2.3997E+00 | -2.5659E+00 | 9.3838E-01 | 0 |
| 3 | -55.006 | -4.7514E-01 | 2.0168E+00 | -4.8765E+00 | 7.9526E+00 | -8.4976E+00 | 4.1064E+00 | 0 |
| 4 | -90 | -4.1856E-01 | 1.8144E+00 | -3.7343E+00 | 5.0303E+00 | -4.9084E+00 | 2.6712E+00 | 0 |
| 5 | -6.0907 | -2.3043E-01 | 6.7545E-01 | -7.2019E-01 | -5.4141E-01 | 1.603E+00 | -6.6898E-01 | 0 |
| 7 | 19.479 | -3.9434E-01 | -8.3301E-01 | 4.5125E+00 | -1.3648E+01 | 1.9134E+01 | -9.6876E+00 | 0 |
| 8 | -35.363 | -1.7298E-01 | -5.8564E-01 | 2.0419E+00 | -3.6174E+00 | 3.4346E+00 | -1.2139E+00 | 0 |
| 9 | -58.18 | 1.3071E-02 | -4.3541E-01 | 1.2213E+00 | -1.4254E+00 | 8.9031E-01 | -2.5336E-01 | 0 |
| 10 | -4.5474 | -4.9155E-01 | 1.0965E+00 | -1.9598E+00 | 2.2619E+00 | -1.3832E+00 | 4.1652E-01 | -4.9482E-02 |
| 11 | 89.999 | -1.8683E-01 | 1.8838E-02 | 6.6165E-02 | -3.2067E-02 | 5.6765E-03 | -3.6025E-04 | -1.2978E-06 |
| 12 | -6.6282 | -1.5137E-01 | 9.8783E-02 | -5.6492E-02 | 2.1903E-02 | -5.2975E-03 | 7.0463E-04 | -3.8602E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.46 | mm | 0.0997 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.06 | mm | 0.104 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.46 | mm | 0.0117 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
