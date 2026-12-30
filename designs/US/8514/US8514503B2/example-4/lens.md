# Miniature camera lens, 4 elements, 5.34 mm, f/3.2

- lens: US8514503B2/example-4
- source: US8514503B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.34
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 5.34
mm at f/3.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02 | 1.171 | 1.542 / 62.9 | element 1, asphere |
| 2 | 25.164 | 0.85 | air | asphere |
| 3 | -1.756 | 0.601 | 1.606 / 26.92 | element 2, asphere |
| 4 | -7.591 | 0.104 | air | asphere |
| 5 | 5.004 | 0.997 | 1.51 / 55.95 | element 3, asphere |
| 6 | -31.054 | 0.16 | air | asphere |
| 7 | 2.016 | 0.89 | 1.51 / 55.95 | element 4, asphere |
| 8 | 1.717 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.516 / 64.14 |  |
| 10 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.13604104 | -3.46981294E-03 | -3.57904549E-03 | -4.05552522E-02 | 2.30184257E-02 | 9.42217459E-03 | -1.028211E-02 | -2.73604112E-02 |
| 2 | -11.0132522 | -5.42305887E-03 | -1.36329705E-02 | 1.51704614E-03 | -2.23616215E-02 | -2.60467478E-03 | 1.26255412E-02 | -7.99698527E-03 |
| 3 | 0.81891161 | -1.12346345E-02 | -7.04348331E-02 | 1.11274893E-01 | -6.37816852E-03 | -4.26819018E-02 | 5.79574814E-03 | 4.61439213E-02 |
| 4 | 1.80872939 | -9.86524809E-02 | -8.98006072E-02 | 1.37539709E-01 | 7.52898415E-03 | -2.89838227E-02 | -5.10112651E-03 | 8.1797983E-03 |
| 5 | -51.0325618 | -1.16050583E-01 | 7.5099901E-02 | 7.68197715E-03 | -1.10986388E-02 | -9.90330038E-03 | 8.09634292E-04 | 3.97349515E-03 |
| 6 | 9.0137761 | -6.4840552E-03 | -1.32834533E-02 | -2.400589E-03 | 9.03168356E-04 | -1.03752524E-03 | -4.99750447E-04 | 4.01040165E-04 |
| 7 | -9.60851329 | 2.12271851E-02 | -6.28917304E-02 | -4.45104871E-03 | 2.97893208E-03 | 2.75785534E-03 | -5.68987297E-04 | -8.67469308E-05 |
| 8 | -6.25127618 | 3.78978624E-02 | -8.02845136E-02 | 2.7805804E-02 | -3.63084558E-03 | -1.22948762E-03 | 4.54824407E-04 | 8.12492402E-05 |

| surface | A10 |
|---|---|
| 1 | 1.51543552E-02 |
| 2 | -6.31537751E-03 |
| 3 | -3.88742079E-02 |
| 4 | -7.23593624E-04 |
| 5 | -1.24372645E-03 |
| 6 | -4.68245771E-05 |
| 7 | 3.19517891E-05 |
| 8 | -4.12390539E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.34 | mm | 0.0214 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
