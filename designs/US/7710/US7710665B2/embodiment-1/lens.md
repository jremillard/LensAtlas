# Miniature camera lens, 5 elements, 5.686 mm

- lens: US7710665B2/embodiment-1
- source: US7710665B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.686
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.686 mm, with a half field
of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.649 | 0.7 | 1.583 / 59.5 | element 1, asphere |
| 2 | -7.776 | 0.06 | air | asphere |
| 3 | -14.607 | 0.65 | 1.697 / 55.5 | element 2 |
| 4 | -4.577 | 0.35 | 1.62 / 36.3 | element 3 |
| 5 | 3.964 | 1.3 | air |  |
| 6 | -11.714 | 0.75 | 1.53 / 55.8 | element 4, asphere |
| 7 | -1.731 | 0.45 | air | asphere |
| 8 | -4.628 | 0.7 | 1.53 / 55.8 | element 5, asphere |
| 9 | 2.775 | 0.6 | air | asphere |
| 10 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.82 | air |  |
| 12 | infinity | -0.008839 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.69117234 | -1.8853279E-04 | -1.2652153E-03 | 1.5392294E-03 | 0 | 0 | 0 |
| 2 | 5.0546153 | 3.9975578E-03 | -6.4048439E-03 | 4.8814698E-03 | 0 | 0 | 0 |
| 6 | -30.965193 | -9.7251149E-04 | -1.8413714E-02 | -2.4845336E-03 | 2.9357524E-03 | -7.3399888E-04 | 0 |
| 7 | -7.957998 | -7.2312563E-02 | 2.4649754E-02 | -1.0068218E-02 | 1.6019546E-03 | 9.6125115E-05 | 0 |
| 8 | -111.15667 | -7.7440323E-02 | 9.8133269E-03 | 5.582738E-03 | -2.0210129E-03 | 2.5215715E-04 | -1.1173052E-05 |
| 9 | -8.2783309 | -5.0290519E-02 | 1.228215E-02 | -1.9267219E-03 | 1.5793272E-04 | -5.9134683E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.686 | mm | 0.0227 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
