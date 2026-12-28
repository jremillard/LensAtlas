# Miniature camera lens, 5 elements, 5.54 mm, f/2.47

- lens: US10890738B2/embodiment-10
- source: US10890738B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 2.47
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.54 mm at f/2.47, with a half field of 22.2 degrees.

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
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.509 | air | stop |
| 2 | 1.4 | 0.722 | 1.545 / 56 | element 1, asphere |
| 3 | 19.458 | 0.047 | air | asphere |
| 4 | -8.912 | 0.201 | 1.7 / 16.9 | element 2, asphere |
| 5 | -21.157 | 0.433 | air | asphere |
| 6 | infinity | 0.08 | air |  |
| 7 | -2.596 | 0.209 | 1.624 / 24 | element 3, asphere |
| 8 | -52.833 | 1.216 | air | asphere |
| 9 | -11.011 | 0.507 | 1.7 / 16.9 | element 4, asphere |
| 10 | -4.261 | 0.252 | air | asphere |
| 11 | -3.402 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 12 | infinity | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.496 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.028533 | -1.3452E-02 | 5.8515E-02 | -1.8817E-01 | 3.2231E-01 | -3.3433E-01 | 1.8344E-01 | -4.4991E-02 |
| 3 | 0 | 1.4701E-02 | 1.1845E-01 | -2.1596E-01 | 1.1389E-01 | -1.2483E-02 | -7.6665E-03 | 0 |
| 4 | 0 | 1.054E-01 | 9.6173E-02 | -1.1322E-01 | 4.2194E-02 | 2.0719E-02 | -1.8114E-02 | 0 |
| 5 | 70.094 | 1.3946E-01 | -2.4673E-02 | 3.1272E-01 | -6.1927E-01 | 6.9136E-01 | -3.3537E-01 | 0 |
| 7 | -52.371 | 4.5847E-02 | 4.144E-01 | -1.1723E+00 | 1.3513E+00 | -7.1944E-01 | 0 | 0 |
| 8 | 0 | 4.3007E-01 | -4.6136E-01 | 9.6536E-01 | -1.7962E+00 | 1.8333E+00 | -7.7396E-01 | 0 |
| 9 | 12.243 | -5.0048E-03 | -8.0417E-03 | -4.1688E-02 | 5.3185E-02 | -4.1445E-02 | 1.8059E-02 | -2.957E-03 |
| 10 | 0.54895 | 1.0376E-02 | -4.1143E-02 | 2.6667E-02 | -7.8649E-03 | -3.9657E-03 | 3.0239E-03 | -4.6724E-04 |
| 11 | -1 | -8.3523E-02 | -5.1447E-02 | 1.6868E-01 | -1.3147E-01 | 5.1447E-02 | -1.096E-02 | 1.1812E-03 |
| 12 | 0 | -1.1352E-01 | 9.2508E-03 | 6.2948E-02 | -6.0246E-02 | 2.899E-02 | -8.1815E-03 | 1.2681E-03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | -4.6891E-05 |
| 12 | -8.2815E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.0222 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.15 | mm | 0.177 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.63 | mm | 0.077 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.26 | mm | 0.0501 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
