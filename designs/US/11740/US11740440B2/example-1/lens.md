# Miniature camera lens, 7 elements, 4.75 mm, f/1.65

- lens: US11740440B2/example-1
- source: US11740440B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 1.65
- half_field_deg: 39.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.75 mm at f/1.65, with a
half field of 39.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.04925 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.0162 | 0.855 | 1.545 / 56.1 | element 1, asphere |
| 3 | 10.6777 | 0.0985 | air | asphere |
| 4 | 7.8452 | 0.23 | 1.678 / 19.2 | element 2, asphere |
| 5 | 3.9716 | 0.3878 | air | asphere |
| 6 | 23.9301 | 0.4937 | 1.545 / 56.1 | element 3, asphere |
| 7 | 235.6627 | 0.2218 | air | asphere |
| 8 | 19.6028 | 0.295 | 1.667 / 20.4 | element 4, asphere |
| 9 | 11.1858 | 0.3527 | air | asphere |
| 10 | -8.0892 | 0.5458 | 1.545 / 56.1 | element 5, asphere |
| 11 | -1.9589 | 0.03 | air | asphere |
| 12 | -121.1201 | 0.5907 | 1.545 / 56.1 | element 6, asphere |
| 13 | -9.0649 | 0.4014 | air | asphere |
| 14 | -4.4666 | 0.43 | 1.545 / 56.1 | element 7, asphere |
| 15 | 2.4404 | 0.1276 | air | asphere |
| 16 | infinity | 0.11 | 1.519 / 64.2 |  |
| 17 | infinity | 0.7128 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.82765 | 0.011347 | 0.009823 | -0.0137 | 0.014829 | -0.00895 | 0.00277 | -0.00032 | -3.4E-05 | 0 |
| 3 | -28.9884 | -0.04024 | 0.035692 | 0.022922 | -0.09447 | 0.107839 | -0.06454 | 0.020211 | -0.00261 | 0 |
| 4 | 2.051852 | -0.08995 | 0.107103 | -0.04344 | -0.04222 | 0.078781 | -0.05385 | 0.018487 | -0.00258 | 0 |
| 5 | -1.62878 | -0.05184 | 0.054827 | 0.045928 | -0.18087 | 0.230994 | -0.15137 | 0.050274 | -0.00615 | 0 |
| 6 | 0 | -0.04558 | 0.007406 | -0.05942 | 0.138064 | -0.20373 | 0.166104 | -0.07072 | 0.012499 | 0 |
| 7 | 0 | -0.07237 | -0.00049 | 0.063973 | -0.15828 | 0.185024 | -0.12747 | 0.047855 | -0.00741 | 0 |
| 8 | -7.50001 | -0.16338 | 0.019482 | 0.0891 | -0.20179 | 0.251654 | -0.18675 | 0.072234 | -0.01103 | 0 |
| 9 | -43.3425 | -0.13969 | 0.053322 | -0.04409 | 0.046303 | -0.02601 | 0.005008 | 0.000495 | -0.00017 | 0 |
| 10 | -35.8472 | -0.04914 | 0.079451 | -0.12508 | 0.104596 | -0.04839 | 0.012091 | -0.00149 | 6.93E-05 | 0 |
| 11 | -1.50001 | 0.04626 | -0.04661 | 0.025667 | -0.01096 | 0.004046 | -0.00093 | 0.000107 | -4.8E-06 | 0 |
| 12 | 7.571482 | 0.087201 | -0.13335 | 0.090564 | -0.03912 | 0.010086 | -0.00147 | 0.000112 | -3.5E-06 | 0 |
| 13 | 5.105203 | 0.089544 | -0.1134 | 0.059939 | -0.01987 | 0.004299 | -0.00058 | 4.26E-05 | -1.3E-06 | 0 |
| 14 | -2.67053 | -0.03831 | -0.05335 | 0.040182 | -0.01152 | 0.001781 | -0.00016 | 7.56E-06 | -1.5E-07 | 0 |
| 15 | -1.23141 | -0.12374 | 0.041768 | -0.01029 | 0.002055 | -0.00033 | 3.77E-05 | -2.8E-06 | 1.14E-07 | -2E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent says only that it is between the first and the second lens.
- The terms A16 to A20 were missing, and A4 of surface 15 was wrong. All terms are now those of the
  patent.
