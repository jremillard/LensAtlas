# Miniature camera lens, 4 elements, 3.73 mm, f/2.1

- lens: US8503112B2/embodiment-5
- source: US8503112B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.1
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.73 mm at f/2.1, with a
half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7365 | 0.443 | 1.535 / 56.3 | element 1, asphere |
| 2 | 15.2059 | 0.05 | air | asphere |
| 3 | infinity | 0.73 | air | stop |
| 4 | -13.978 | 0.3 | 1.633 / 23.4 | element 2, asphere |
| 5 | 7.4434 | 0.159 | air | asphere |
| 6 | -7.9072 | 1.983 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.16023 | 0.07 | air | asphere |
| 8 | 1.20264 | 0.446 | 1.633 / 23.4 | element 4, asphere |
| 9 | 0.70245 | 1.3 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.446832 | 3.91927E-03 | -3.15557E-02 | 3.05585E-02 | -2.87301E-02 | -5.4389E-04 | 0 | 0 |
| 2 | -43 | -2.1691E-02 | -2.01372E-02 | -1.1915E-02 | -5.2004E-03 | 3.6676E-04 | 0 | 0 |
| 4 | 43 | -1.44944E-01 | 1.14304E-02 | -2.57621E-02 | -7.47488E-03 | -3.48922E-03 | 0 | 0 |
| 5 | -57.3519 | -6.3887E-02 | 1.57988E-02 | -5.55882E-03 | 1.12494E-03 | 4.24126E-05 | 0 | 0 |
| 6 | -4.79981 | 3.70129E-02 | -4.09632E-02 | 3.26666E-02 | -1.51638E-02 | 4.25083E-03 | -6.44902E-04 | 4.0568E-05 |
| 7 | -2.4284 | -3.38933E-02 | 1.24292E-03 | -3.8796E-04 | -1.94819E-04 | 3.591E-05 | 1.4164E-05 | 0 |
| 8 | -4.38765 | -6.12725E-03 | -3.53067E-03 | 6.21667E-04 | 4.68332E-06 | -1.10846E-05 | 1.38917E-06 | -7.38595E-08 |
| 9 | -2.74142 | -1.84274E-02 | 1.13967E-03 | 1.44613E-04 | -7.95838E-05 | 1.45672E-05 | -1.22414E-06 | 3.73632E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.17 | mm | 0.0494 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.63 | mm | 0.061 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.08 | mm | 0.0326 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
