# Miniature camera lens, 4 elements, 3.64 mm

- lens: US10915997B2/example-5
- source: US10915997B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging device and imaging lens". It
has 4 elements and 7 aspheric surfaces. The focal length is 3.64 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 1.423 | 0.668 | 1.535 / 56.3 | 1 in the patent, element 1 |
| 3 | -11.646 | 0.03 | air | 2 in the patent, asphere |
| 4 | -2600 | 0.3 | 1.635 / 23.9 | 3 in the patent, element 2, asphere |
| 5 | 3.081 | 0.651 | air | 4 in the patent, asphere |
| 6 | -4.324 | 1.035 | 1.534 / 55.6 | 5 in the patent, element 3, asphere |
| 7 | -1.019 | 0.1 | air | 6 in the patent, asphere |
| 8 | 8.144 | 0.43 | 1.535 / 56.3 | 7 in the patent, element 4, asphere |
| 9 | 0.851 | 0.6 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 | 9 in the patent |
| 11 | infinity | 0.29 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -1.4608E-02 | 0 | -3.5131E-01 | 0 | 4.6933E-01 | 0 |
| 4 | 0 | 0 | 4.7912E-02 | 0 | -3.7644E-01 | 0 | 5.6709E-01 | 0 |
| 5 | 0 | 0 | 1.297E-01 | 0 | -1.304E-01 | 0 | 2.524E-01 | 0 |
| 6 | 0 | 0 | -3.4989E-02 | 0 | -2.6997E-01 | 0 | 3.3778E-01 | 0 |
| 7 | -4.4273 | 0 | -1.5399E-01 | 0 | 5.4303E-02 | 0 | -4.6681E-03 | 0 |
| 8 | -1.9058 | -1.2171E-01 | -2.9753E-01 | -4.0073E-01 | 1.2665E+00 | -1.0149E+00 | 3.7593E-01 | -6.6776E-02 |
| 9 | -4.8774 | -1.3807E-01 | -2.9291E-01 | 4.5909E-01 | -2.4415E-01 | 4.0003E-02 | 8.5755E-03 | -3.5138E-03 |

| surface | A10 |
|---|---|
| 3 | -3.5396E-01 |
| 4 | -3.1084E-01 |
| 5 | -5.5415E-02 |
| 6 | -2.174E-01 |
| 7 | 8.7754E-04 |
| 8 | 4.5278E-03 |
| 9 | 2.8408E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
