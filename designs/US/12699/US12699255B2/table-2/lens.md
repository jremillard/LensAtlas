# Miniature camera lens, 5 elements, 3.63 mm, f/1.17

- lens: US12699255B2/table-2
- source: US12699255B2
- example: TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 1.17
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by YOKOHAMA LEADING DESIGN LIMITED PARTNERSHIP COMPANY from the patent
"Wide-angle lens". It has 5 elements and 8 aspheric surfaces. The focal length is 3.63 mm at f/1.17,
with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1.17 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.217 | 0.23 | 1.53 / 56.3 | element 1, asphere |
| 2 | 3.999 | 3.239 | air | asphere |
| 3 | 4.885 | 2.5 | 1.53 / 57.1 | element 2, asphere |
| 4 | infinity | 2.551 | 1.53 / 57.1 | element 3 |
| 5 | -4.934 | 0.05 | air | asphere |
| 6 | 5.952 | 1.984 | 1.53 / 57.1 | element 4, asphere |
| 7 | -16.639 | 2.126 | air | asphere |
| 8 | -3.123 | 0.2 | 1.53 / 30.0 | element 5, asphere |
| 9 | -30.474 | 0.372686 | air | asphere |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.619E-04 | 1.54E-05 | 8.507E-06 | 5.916E-08 | -2.389E-08 |
| 2 | 0.061 | -2.581E-04 | -4.353E-05 | 5.451E-06 | 3.076E-06 | 5.267E-08 |
| 3 | -0.003981 | -3.463E-03 | -2.546E-04 | -1.673E-05 | -2.546E-07 | 2.474E-07 |
| 5 | 0 | 4.113E-04 | -1.708E-04 | -2.565E-05 | 8.466E-08 | 1.321E-06 |
| 6 | 0 | -1.013E-03 | 7.391E-04 | -1.597E-04 | -3.815E-05 | 1.202E-05 |
| 7 | 0 | 3.056E-03 | -2.937E-04 | -7.596E-05 | -3.376E-06 | 4.252E-06 |
| 8 | 0.842 | -8.148E-03 | -2.056E-04 | 5.995E-05 | 2.333E-05 | 6.343E-06 |
| 9 | 0 | 7.904E-03 | -1.777E-03 | 4.417E-05 | 2.59E-05 | -2.6E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0629 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.337 for the last distance. There the rays do not meet: they come together
  0.3727 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (3.685 mm) can differ a little from the printed one.
- The text only says that the stop is between the lens groups G1 and G2 or G2 and G3. Surface 5 is
  our choice. Rays from the whole field come together best with it.
