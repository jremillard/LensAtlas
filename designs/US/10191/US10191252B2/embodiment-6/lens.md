# Miniature camera lens, 8 elements, 4.2 mm, f/2.12

- lens: US10191252B2/embodiment-6
- source: US10191252B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.12
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
system, image capturing apparatus and electronic device". It has 8 elements and 12 aspheric
surfaces. The focal length is 4.2 mm at f/2.12, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.344 | air | stop |
| 2 | 1.638 | 0.619 | 1.515 / 56.5 | element 1, asphere |
| 3 | -5.759 | 0.014 | 1.485 / 53.2 | element 2, asphere |
| 4 | 9.845 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 5 | 5.296 | 0.38 | air | asphere |
| 6 | -4.618 | 0.408 | 1.559 / 40.4 | element 4, asphere |
| 7 | -0.677 | 0.034 | 1.485 / 53.2 | element 5, asphere |
| 8 | -1.755 | 0.33 | 1.66 / 20.4 | element 6, asphere |
| 9 | -12.927 | 0.426 | air | asphere |
| 10 | 16.988 | 0.434 | 1.559 / 40.4 | element 7, asphere |
| 11 | -2.436 | 0.594 | air | asphere |
| 12 | 27.836 | 0.412 | 1.544 / 56 | element 8, asphere |
| 13 | 1.407 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3995 | -1.4449E-02 | 3.2193E-02 | -6.6983E-02 | 6.7546E-02 | -2.7278E-02 | 0 | 0 |
| 3 | 22.171 | -4.8548E-02 | 2.8071E-01 | 1.7196E-01 | -2.9222E-01 | -1.8977E-04 | 0 | 0 |
| 4 | 86.913 | -1.0827E-01 | 1.3005E-01 | -1.1996E-01 | 8.0454E-02 | -7.7344E-02 | 3.3836E-02 | 0 |
| 5 | -1 | -2.3022E-02 | 1.7922E-02 | -9.2928E-02 | 1.3703E-01 | -1.1662E-01 | 3.8446E-02 | 0 |
| 6 | -16.436 | -5.1266E-02 | -8.707E-02 | -1.2703E-02 | 2.1775E-02 | -4.9965E-02 | 4.2017E-02 | 0 |
| 7 | -5.8248 | 7.8332E-01 | -7.4649E-01 | -2.1497E+00 | 5.6298E+00 | -6.6361E+00 | 3.9794E+00 | -8.8087E-01 |
| 8 | -24.491 | -6.389E-02 | -1.0859E-01 | -1.3931E-01 | -2.447E-01 | 9.5174E-01 | -7.3439E-01 | 1.6281E-01 |
| 9 | 88.815 | -2.0002E-01 | 3.507E-01 | -6.8616E-01 | 8.1238E-01 | -5.2958E-01 | 1.8022E-01 | -2.3982E-02 |
| 10 | 89.961 | -6.9092E-02 | 1.0804E-01 | -1.3705E-01 | 7.9025E-02 | -2.735E-02 | 5.6132E-03 | -5.2009E-04 |
| 11 | -28.649 | -1.8419E-01 | 2.8375E-01 | -2.1514E-01 | 8.5442E-02 | -1.7896E-02 | 1.8293E-03 | -7.156E-05 |
| 12 | -90 | -3.8459E-01 | 3.0545E-01 | -1.4779E-01 | 4.4245E-02 | -7.704E-03 | 7.0906E-04 | -2.659E-05 |
| 13 | -9.4596 | -1.3415E-01 | 7.78E-02 | -2.9564E-02 | 6.9356E-03 | -9.8723E-04 | 7.6946E-05 | -2.4865E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.34 | mm | 0.147 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.37 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00015 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
