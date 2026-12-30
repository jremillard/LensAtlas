# Miniature camera lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-17
- source: US10488634B2
- example: TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.2 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -253.835 | 0.34 | 1.53110 / 56.00 | element 1 |
| 2 | 0.690 | 0.31 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | infinity | 0.06 | air |  |
| 5 | 3.237 | 0.88 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.030 | 0.11 | air | asphere |
| 7 | 3.107 | 0.68 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.685 | 1.43 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.303 | 3.88451E-01 | -3.70357E-01 | -3.97592E+00 |
| 5 | -1 | 2.4781E-01 | -1.75185E-01 | -2.72788E+00 |
| 6 | -1 | 5.41975E-02 | -3.21763E-02 | -9.95886E-03 |
| 7 | -1 | 2.1797E-02 | -1.62655E-02 | -1.4736E-02 |
| 8 | -1 | 1.09898E-01 | 3.33263E-02 | -3.23571E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0089 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- The printed angle is the full field; half of it is given here.
