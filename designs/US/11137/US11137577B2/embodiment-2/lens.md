# Miniature camera lens, 5 elements, 6.81 mm, f/2.7

- lens: US11137577B2/embodiment-2
- source: US11137577B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.81
- f_number: 2.7
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 5 elements and 12 aspheric surfaces. The
focal length is 6.81 mm at f/2.7, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.665 | air | stop |
| 2 | 1.57 | 0.958 | 1.545 / 56.1 | element 1, asphere |
| 3 | 12.493 | 0.184 | air | asphere |
| 4 | 23.199 | 0.2 | 1.639 / 23.2 | element 2, asphere |
| 5 | 3.051 | 0.515 | air | asphere |
| 6 | 9.971 | 0.301 | 1.669 / 19.4 | element 3, asphere |
| 7 | 9.247 | 1.614 | air | asphere |
| 8 | -7.695 | 0.284 | 1.544 / 56 | element 4, asphere |
| 9 | 3.389 | 0.081 | air | asphere |
| 10 | 20.078 | 0.947 | 1.642 / 22.5 | element 5, asphere |
| 11 | -32.045 | 0.126 | air | asphere |
| 12 | infinity | 0.28 | 1.669 / 19.4 | asphere |
| 13 | infinity | 0.25 | air | asphere |
| 14 | infinity | 0.08 | 1.517 / 64.2 |  |
| 15 | infinity | 0.169 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15253 | 1.3513E-03 | 1.0817E-02 | -5.2369E-03 | 1.7148E-03 | 1.8382E-03 | 0 | 0 |
| 3 | 29.794 | -3.6803E-02 | 5.9948E-02 | 2.6342E-03 | -2.8048E-02 | 1.9169E-02 | -8.6728E-03 | 0 |
| 4 | 90 | -1.089E-01 | 1.8246E-01 | 1.2834E-01 | -4.3767E-01 | 3.1989E-01 | -8.847E-02 | 0 |
| 5 | -4.01 | -3.8928E-02 | 1.7866E-01 | 2.0263E-01 | -4.5447E-01 | 2.1913E-01 | 0 | 0 |
| 6 | -3.3223 | -1.7583E-03 | 5.3294E-02 | 1.7139E-01 | -3.3167E-01 | 2.4837E-01 | -7.4194E-02 | 0 |
| 7 | 44.431 | -3.9192E-03 | 1.7962E-01 | -2.4573E-01 | 2.9949E-01 | -1.8979E-01 | 4.1144E-02 | 0 |
| 8 | -27.492 | -1.7792E-01 | 2.5534E-02 | 5.0745E-03 | 2.7796E-02 | -2.527E-02 | 8.0169E-03 | -8.9682E-04 |
| 9 | 0.4216 | -2.1398E-01 | 1.1218E-01 | -4.5236E-02 | 1.5484E-02 | -3.9825E-03 | 5.8362E-04 | -3.5377E-05 |
| 10 | 49.33 | -7.5039E-02 | 8.305E-02 | -4.2888E-02 | 1.1767E-02 | -1.6559E-03 | 8.17E-05 | 1.93E-06 |
| 11 | 64.977 | 4.8157E-03 | -1.0067E-01 | 9.1845E-02 | -3.6632E-02 | 7.6442E-03 | -8.2933E-04 | 3.7086E-05 |
| 12 | 0 | 7.5135E-02 | -1.4281E-01 | 8.2236E-02 | -2.319E-02 | 3.4364E-03 | -2.5766E-04 | 7.7441E-06 |
| 13 | 0 | -1.318E-02 | -1.5139E-03 | 3.8853E-04 | -2.6921E-05 | 8.7007E-07 | -1.3807E-08 | 8.857E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.81 | mm | 0.0272 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -228.54 | mm | 1.83 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.29 | mm | 0.0343 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.37 | mm | 0.155 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
