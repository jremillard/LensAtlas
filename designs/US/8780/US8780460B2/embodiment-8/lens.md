# Miniature camera lens, 5 elements, 2 mm, f/2.45

- lens: US8780460B2/embodiment-8
- source: US8780460B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2.45
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 2 mm at f/2.45, with a half field of 37.5
degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.009 | air | stop |
| 2 | 1.195 | 0.331 | 1.535 / 56.3 | element 1, asphere |
| 3 | 3.21 | 0.085 | air | asphere |
| 4 | 1.318 | 0.208 | 1.633 / 23.4 | element 2, asphere |
| 5 | 1.462 | 0.134 | air | asphere |
| 6 | -2.464 | 0.437 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.356 | 0.07 | air | asphere |
| 8 | -1.432 | 0.19 | 1.633 / 23.4 | element 4, asphere |
| 9 | -1.142 | 0.035 | air | asphere |
| 10 | 1.305 | 0.474 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.669 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.31771 | -8.358E-02 | -2.8335E-01 | -7.5472E-01 | 1.5454E-01 | -2.8493E+01 | -1.4193E+00 | 0 |
| 3 | -50.388 | -1.1549E+00 | 5.0953E-01 | -7.9828E+00 | 2.128E+01 | 1.8624E+00 | -1.1655E+02 | 0 |
| 4 | -5.5945 | -1.3222E+00 | -2.1261E+00 | -8.8093E+00 | 4.1476E+01 | -3.5077E+01 | -2.4907E+01 | 0 |
| 5 | 0.011154 | -4.8758E-01 | -3.7912E+00 | 6.3651E+00 | 1.0467E+01 | -6.6047E+01 | 9.2779E+01 | 0 |
| 6 | -3.5226 | -9.7809E-02 | -8.2686E-01 | 2.7721E+00 | -9.2456E+00 | 1.0783E+01 | 6.7946E+01 | -1.0506E+02 |
| 7 | 0.88884 | -1.3789E+00 | 1.3752E+00 | 3.6148E+00 | -7.6936E+00 | 2.3264E+00 | 1.0538E+01 | 0 |
| 8 | -30.808 | -4.7852E-01 | -1.3696E-01 | 5.7212E+00 | -2.1342E+01 | 3.4446E+01 | -3.1398E+01 | 1.7055E+00 |
| 9 | -6.3221 | 3.2248E-01 | 1.4318E+00 | -5.4056E+00 | 8.9011E+00 | -8.3328E+00 | 3.7616E+00 | -3.8981E-01 |
| 10 | -7.1295 | -1.617E+00 | 4.4003E+00 | -8.0201E+00 | 1.05E+01 | -8.8558E+00 | 4.2084E+00 | -8.9392E-01 |
| 11 | -4.8749 | -6.9456E-01 | 1.3147E+00 | -1.9642E+00 | 1.9847E+00 | -1.3001E+00 | 4.9119E-01 | -8.0482E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.59 | mm | 0.109 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.96 | mm | 0.0397 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.1 | mm | 0.0568 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
