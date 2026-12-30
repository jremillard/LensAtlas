# Miniature camera lens, 6 elements, 5.53 mm, f/1.89

- lens: US11573398B2/example-5
- source: US11573398B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 1.89
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 5.53 mm at f/1.89, with a
half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6283 | air | 0 in the patent, stop |
| 2 | 1.9349 | 0.9175 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.8064 | 0.1035 | air | 2 in the patent, asphere |
| 4 | 11.2023 | 0.3 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.2379 | 0.372 | air | 4 in the patent, asphere |
| 6 | 29.6129 | 0.4062 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -2411.5654 | 0.3216 | air | 6 in the patent, asphere |
| 8 | -844.5684 | 0.37 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 69.5992 | 0.5194 | air | 8 in the patent, asphere |
| 10 | 14.3111 | 0.7969 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -2.1975 | 0.4704 | air | 10 in the patent, asphere |
| 12 | -1.35 | 0.4992 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -46.9527 | 0.6312 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2968 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0789 | -6.6847e-05 | -0.0067733 | 0.025174 | -0.050044 | 0.058073 | -0.040869 | 0.017003 | -0.0038381 | 0.00035442 |
| 3 | -96.8411 | -0.026749 | 0.017583 | 0.0502 | -0.14247 | 0.18617 | -0.14448 | 0.066657 | -0.016817 | 0.0017805 |
| 4 | 60.1234 | -0.074267 | 0.093361 | -0.067006 | 0.068385 | -0.10288 | 0.11076 | -0.069465 | 0.023313 | -0.0032449 |
| 5 | 2.7237 | -0.033908 | 0.029874 | 0.21081 | -0.85797 | 1.8736 | -2.4905 | 1.9829 | -0.86506 | 0.15918 |
| 6 | -28.1724 | -0.063461 | -0.015614 | 0.19107 | -0.75238 | 1.5827 | -2.0089 | 1.5283 | -0.64412 | 0.116 |
| 7 | -99 | -0.081341 | 0.04593 | -0.0759 | 0.075137 | -0.046638 | 0.0052489 | 0.014885 | -0.010356 | 0.0022754 |
| 8 | -99 | -0.12318 | 0.098355 | -0.16876 | 0.23856 | -0.2439 | 0.16692 | -0.071487 | 0.017279 | -0.0018008 |
| 9 | 0 | -0.11763 | 0.083308 | -0.099563 | 0.096737 | -0.065152 | 0.02933 | -0.00823 | 0.0012938 | -8.7255e-05 |
| 10 | -75.7666 | -0.048204 | 0.0016355 | 0.0047023 | -0.0086459 | 0.005207 | -0.0015284 | 0.00020879 | -5.7128e-06 | -8.4875e-07 |
| 11 | -0.8032 | 0.018105 | -0.019108 | 0.018349 | -0.01173 | 0.0046834 | -0.0011102 | 0.00015272 | -1.1341e-05 | 3.5362e-07 |
| 12 | -3.0447 | -0.032924 | 0.0090991 | -0.00028884 | 0.00011643 | -8.8681e-05 | 1.8501e-05 | -1.8111e-06 | 8.803e-08 | -1.7254e-09 |
| 13 | 98 | 0.013434 | -0.015067 | 0.0065366 | -0.0018045 | 0.00031883 | -3.5952e-05 | 2.4859e-06 | -9.5111e-08 | 1.5296e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.14 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.407 mm and the patent prints 5.53. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
