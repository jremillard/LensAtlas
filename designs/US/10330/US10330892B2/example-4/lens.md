# Miniature camera lens, 8 elements, 9.62 mm, f/1.4

- lens: US10330892B2/example-4
- source: US10330892B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.62
- f_number: 1.4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 8 elements and
16 aspheric surfaces. The focal length is 9.62 mm at f/1.4, with a half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.654 | 1.44 | 1.5443 / 55.86 | element 1, asphere |
| 2 | -52.527 | 0.007 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 28.912 | 0.842 | 1.5348 / 55.66 | element 2, asphere |
| 5 | -118.994 | 0.025 | air | asphere |
| 6 | 5.861 | 0.582 | 1.6503 / 21.54 | element 3, asphere |
| 7 | 3.611 | 1.18 | air | asphere |
| 8 | -56.607 | 1.153 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -20.09 | 0.03 | air | asphere |
| 10 | 29.194 | 1.42 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 20.931 | 0.717 | air | asphere |
| 12 | -71.271 | 1.06 | 1.5443 / 55.86 | element 6, asphere |
| 13 | -4.273 | 0.03 | air | asphere |
| 14 | 39.334 | 1.314 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 12.785 | 1.091 | air | asphere |
| 16 | -596.915 | 0.976 | 1.5348 / 55.66 | element 8, asphere |
| 17 | 4.724 | 0.6 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.044E-04 | -1.134E-04 | 7.029E-06 | -5.055E-07 | 0 | 0 | 0 |
| 2 | 0 | 3.227E-05 | 5.863E-05 | -4.682E-06 | -1.102E-07 | 0 | 0 | 0 |
| 4 | 0 | 9.688E-04 | 8.367E-06 | 6.253E-06 | -3.811E-07 | 0 | 0 | 0 |
| 5 | 0 | 1.467E-04 | -5.099E-06 | -7.302E-06 | 2.23E-07 | 0 | 0 | 0 |
| 6 | 0 | -1.06E-02 | 1.133E-03 | -9.659E-05 | 3.085E-06 | 0 | 0 | 0 |
| 7 | 0 | -1.329E-02 | 1.165E-03 | -1.134E-04 | 4.749E-06 | -1.938E-07 | 0 | 0 |
| 8 | 0 | 7.142E-04 | -4.235E-04 | 2.352E-05 | -1.274E-06 | 0 | 0 | 0 |
| 9 | 0 | -1.174E-03 | -2.137E-04 | -7.893E-06 | 1.974E-06 | 0 | 0 | 0 |
| 10 | 0 | -5.103E-03 | 4.127E-06 | 1.013E-05 | 0 | 0 | 0 | 0 |
| 11 | 0 | -5.227E-03 | -1.359E-04 | 2.546E-06 | 0 | 0 | 0 | 0 |
| 12 | 0 | -2.272E-03 | 2.129E-04 | -3.919E-05 | 1.324E-06 | 0 | 0 | 0 |
| 13 | -2.212 | 1.136E-03 | 1.929E-04 | -2.471E-05 | 8.844E-07 | 0 | 0 | 0 |
| 14 | 0 | 2.994E-04 | -6.053E-05 | -4.085E-05 | 5.056E-06 | -2.651E-07 | 5.185E-09 | 0 |
| 15 | 0 | 3.755E-04 | -4.308E-04 | 3.645E-05 | -1.847E-06 | 5.787E-08 | -1.028E-09 | 7.869E-12 |
| 16 | 0 | -6.789E-03 | 1.284E-04 | 1.574E-05 | -8.775E-07 | 1.751E-08 | -1.262E-10 | 0 |
| 17 | -6.517 | -5.093E-03 | 2.558E-04 | -9.904E-06 | 2.414E-07 | -3.223E-09 | 1.835E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.62 | mm | 0.0385 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 57.6 | mm | 0.461 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -147.07 | mm | 1.18 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.3 | mm | 0.0664 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -31.43 | mm | 0.251 | printed | TABLE-US-00004 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -8.76 | mm | 0.0701 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.4 deg | 7 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
