# Miniature camera lens, 6 elements, 3.55 mm, f/1.95

- lens: US10007093B2/embodiment-6
- source: US10007093B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 1.95
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.55 mm at f/1.95, with a half field of 43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.248 | air | stop |
| 2 | 1.786 | 0.437 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.377 | 0.239 | air | asphere |
| 4 | 3.717 | 0.25 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.236 | 0.05 | air | asphere |
| 6 | 3.911 | 0.891 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.918 | 0.234 | air | asphere |
| 8 | -3.856 | 0.35 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.577 | 0.05 | air | asphere |
| 10 | 7.342 | 0.4 | 1.639 / 23.5 | element 5, asphere |
| 11 | 5.294 | 0.55 | air | asphere |
| 12 | -3.937 | 0.5 | 1.544 / 55.9 | element 6, asphere |
| 13 | 2.671 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.86744 | 1.6296E-02 | 1.0704E-02 | 4.2208E-04 | 1.2134E-03 |
| 3 | 1 | -4.4842E-02 | 1.0621E-02 | -6.9362E-03 | -8.3038E-03 |
| 4 | -1 | -2.0404E-01 | 7.1462E-02 | -5.9552E-02 | 1.2243E-02 |
| 5 | -3.659 | -1.3732E-01 | 6.7485E-02 | -2.6286E-02 | 1.2488E-02 |
| 6 | -24.112 | 2.1621E-02 | -3.3823E-02 | 1.6099E-02 | -2.0231E-04 |
| 7 | -47.851 | -6.5314E-02 | -4.7417E-02 | 1.169E-02 | 1.08E-03 |
| 8 | 7.4884 | 5.6414E-02 | -4.1564E-02 | 1.6029E-02 | -2.1909E-03 |
| 9 | -7.9776 | -9.6645E-02 | 1.2165E-01 | -4.481E-02 | 5.1512E-03 |
| 10 | -47.178 | -2.8223E-02 | -3.1882E-02 | 1.3335E-02 | -4.3825E-03 |
| 11 | -1 | -4.6854E-02 | -1.6954E-02 | 4.7055E-03 | -3.4456E-04 |
| 12 | -7.9079 | -6.9972E-02 | -3.0491E-02 | 1.7895E-02 | -1.99E-03 |
| 13 | -1.125 | -8.7959E-02 | 1.8737E-02 | -2.0595E-03 | 8.7784E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.35 | mm | 0.0508 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.11 | mm | 0.0729 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.17 | mm | 0.257 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.85 | mm | 0.0228 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
