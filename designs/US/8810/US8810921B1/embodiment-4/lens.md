# Miniature camera lens, 5 elements, 3.5 mm, f/2.2

- lens: US8810921B1/embodiment-4
- source: US8810921B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.5 mm at f/2.2, with a half field
of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.138 | air | stop |
| 2 | 1.876 | 0.369 | 1.535 / 55.7 | element 1, asphere |
| 3 | 2.016 | 0.082 | air | asphere |
| 4 | 1.68 | 0.384 | 1.544 / 55.9 | element 2, asphere |
| 5 | 7.599 | 0.307 | air | asphere |
| 6 | -3.216 | 0.439 | 1.64 / 23.3 | element 3, asphere |
| 7 | 26.366 | 0.133 | air | asphere |
| 8 | 38.78 | 0.915 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.323 | 0.35 | air | asphere |
| 10 | 1.77 | 0.373 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.811 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.7904 | 1.3058E-01 | -1.5256E-02 | -5.5743E-01 | 1.5032E+00 | -2.1041E+00 | 1.5344E+00 | -5.5299E-01 |
| 3 | -9.0468 | -7.5692E-02 | -1.8656E-01 | 3.0255E-01 | -8.376E-01 | 8.9022E-01 | -2.99E-01 | -1.0451E-01 |
| 4 | -3.0347 | -1.0292E-01 | -1.5828E-01 | 2.1321E-01 | -8.542E-01 | 7.5425E-01 | -3.4386E-01 | 2.142E-01 |
| 5 | -15.387 | -8.2622E-02 | -1.5455E-01 | 1.3519E-02 | -3.7999E-01 | 5.654E-01 | -2.1527E-01 | 6.2571E-02 |
| 6 | 1.5718 | -1.8314E-01 | -1.5198E-01 | 3.6174E-01 | -6.2881E-01 | 1.131E+00 | -8.2482E-01 | 2.0267E-01 |
| 7 | -1 | -1.4088E-01 | 2.0301E-01 | -5.2003E-01 | 7.319E-01 | -4.4687E-01 | 1.055E-01 | -4.8278E-04 |
| 8 | -20 | -4.9962E-02 | 3.9502E-01 | -9.251E-01 | 1.0446E+00 | -6.2946E-01 | 1.9093E-01 | -2.2743E-02 |
| 9 | -2.4573 | -1.5521E-02 | 1.1358E-01 | -7.6652E-02 | 9.5869E-03 | 1.6472E-02 | -8.9702E-03 | 1.359E-03 |
| 10 | -18.019 | -1.4774E-01 | 5.7248E-02 | -1.6308E-02 | 4.3131E-03 | -8.3559E-04 | 1.0804E-04 | -8.7888E-06 |
| 11 | -3.8813 | -1.2257E-01 | 5.5511E-02 | -1.8736E-02 | 4.1165E-03 | -5.7251E-04 | 4.6305E-05 | -1.6703E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 26.3 | mm | 0.21 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.88 | mm | 0.031 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.37 | mm | 0.019 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
