# Miniature camera lens, 5 elements, 3.354 mm, f/1.8

- lens: US10739564B2/table-2
- source: US10739564B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.354
- f_number: 1.8
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.354 mm at
f/1.8, with a half field of 40.7 degrees.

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
- Half field: 40.695 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.376 | air | stop in the patent, stop |
| 2 | 1.228 | 0.573 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 4.609 | 0.078 | air | 2 in the patent, asphere |
| 4 | 157.569 | 0.201 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 6.255 | 0.377 | air | 4 in the patent, asphere |
| 6 | -6.05 | 0.258 | 2.024 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | -8.049 | 0.32 | air | 6 in the patent, asphere |
| 8 | -5.977 | 0.581 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | -0.962 | 0.313 | air | 8 in the patent, asphere |
| 10 | -2.624 | 0.295 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 1.522 | 0.329 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.469 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.022715 | -1.4757E-02 | 1.1203E-01 | -4.4188E-01 | 1.0203E+00 | -1.4794E+00 | 1.2352E+00 | -5.0464E-01 |
| 3 | -57.623 | 8.79E-03 | -3.381E-01 | 1.4926E+00 | -3.9812E+00 | 6.2918E+00 | -5.3641E+00 | 1.8304E+00 |
| 4 | -7.8407 | -4.7472E-02 | 1.8389E-01 | 3.8677E-02 | -2.2352E-01 | 2.0831E-01 | 5.8972E-02 | -1.1034E-01 |
| 5 | 38.51 | -4.9444E-02 | 1.319E+00 | -7.6279E+00 | 2.9276E+01 | -6.4191E+01 | 7.5351E+01 | -3.6835E+01 |
| 6 | 57.425 | -2.3239E-01 | 5.6298E-01 | -4.0021E+00 | 1.6503E+01 | -3.8501E+01 | 4.7671E+01 | -2.4281E+01 |
| 7 | -3.7517 | -1.7318E-01 | -3.7778E-02 | 3.786E-01 | -1.1212E+00 | 1.5877E+00 | -9.7466E-01 | 1.7741E-01 |
| 8 | -7.6776 | -7.6583E-02 | 1.1822E-01 | -1.845E-01 | 1.8399E-01 | -9.1175E-02 | 2.1364E-02 | -1.8989E-03 |
| 9 | -1.0029 | 2.5149E-01 | -2.526E-01 | 2.4027E-01 | -1.3001E-01 | 4.087E-02 | -7.1651E-03 | 5.4142E-04 |
| 10 | -14.985 | -9.2344E-02 | 3.8552E-02 | -6.5874E-03 | 1.0395E-03 | -2.207E-04 | 3.1058E-05 | -1.7088E-06 |
| 11 | -13.453 | -8.7717E-02 | 4.3906E-02 | -1.9056E-02 | 5.2653E-03 | -9.0575E-04 | 8.7475E-05 | -3.4368E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.354 | mm | 0.0134 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.893 | mm | 0.0231 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.767 | mm | 0.0781 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.244 | mm | 0.202 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.018 | mm | 0.0161 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.751 | mm | 0.014 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.695 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, focal lengths of the elements, focal length, number of surfaces.
- **Doubtful values** `f_element2` (calculated -9.85336), `f_element3` (calculated -25.4514):
  printed Table 1 value differs by under 1% from what the rounded radii and indices of Table 2 give.
