# Miniature camera lens, 5 elements, 3.33 mm, f/2.2

- lens: US8947790B2/embodiment-3
- source: US8947790B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.33 mm at f/2.2, with a half field of
40 degrees.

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
| 1 | infinity | -0.179 | air | stop |
| 2 | 1.644 | 0.443 | 1.572 / 56 | element 1, asphere |
| 3 | 2.62 | 0.093 | air | asphere |
| 4 | 1.974 | 0.341 | 1.572 / 56 | element 2, asphere |
| 5 | 2.435 | 0.287 | air | asphere |
| 6 | -738.441 | 0.432 | 1.572 / 56 | element 3, asphere |
| 7 | -3.971 | 0.426 | air | asphere |
| 8 | -6.112 | 0.496 | 1.65 / 21.4 | element 4, asphere |
| 9 | 11.595 | 0.05 | air | asphere |
| 10 | 1.685 | 0.978 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.442 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.168 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14173 | -1.4759E-02 | 7.8618E-02 | -1.9308E-01 | 3.3018E-01 | -2.8297E-01 | 1.4322E-01 | -6.9051E-07 |
| 3 | -21.717 | -3.8527E-02 | -1.1428E-01 | 7.1873E-01 | -1.4257E+00 | 1.3391E+00 | -2.0797E-01 | 1.0587E-06 |
| 4 | -1.8679 | -2.3609E-01 | -5.4602E-02 | 5.9004E-01 | -1.1536E+00 | 1.0406E+00 | -2.097E-01 | -1.0539E-06 |
| 5 | -1.3934 | -8.5611E-02 | -1.7608E-01 | 2.2556E-01 | -7.7817E-02 | -2.7377E-01 | 2.407E-01 | 4.4987E-06 |
| 6 | -30 | -2.6367E-02 | -2.0196E-01 | -2.4407E-01 | 2.059E+00 | -5.0196E+00 | 5.315E+00 | -1.9761E+00 |
| 7 | -30 | -5.8584E-02 | -8.2091E-02 | -5.8696E-01 | 1.9152E+00 | -2.6556E+00 | 1.7546E+00 | -3.8926E-01 |
| 8 | 5 | 2.8145E-01 | -6.2529E-01 | 5.7068E-01 | -4.1301E-01 | 1.5241E-01 | -2.5786E-02 | 5.9081E-03 |
| 9 | -30 | 8.3982E-02 | -1.5592E-01 | 9.2561E-02 | -3.8724E-02 | 1.2083E-02 | -2.1757E-03 | 1.5739E-04 |
| 10 | -1.2604 | -3.4077E-01 | 2.0024E-01 | -7.188E-02 | 1.6736E-02 | -2.4289E-03 | 1.9959E-04 | -7.1869E-06 |
| 11 | -2.71 | -1.5331E-01 | 8.6E-02 | -3.8494E-02 | 1.132E-02 | -1.9603E-03 | 1.7955E-04 | -6.7015E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.62 | mm | 0.053 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.35 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.98 | mm | 0.0558 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.09 | mm | 0.0487 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 43.6 | mm | 0.349 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 43.97): weak element; the printed rounded radii give
  43.97, within their rounding of 43.60.
