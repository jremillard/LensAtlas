# Miniature camera lens, 6 elements, 4.73 mm, f/1.41

- lens: US11550131B2/example-4
- source: US11550131B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.73
- f_number: 1.41
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging apparatus and
electronic device". It has 6 elements and 12 aspheric surfaces. The patent prints no focal length;
the table gives 4.757 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1175.882 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4184 | air | 0 in the patent, stop |
| 2 | 2.4375 | 0.7092 | 1.57 / 61.8 | 1 in the patent, element 1, asphere |
| 3 | 3.8713 | 0.2103 | air | 2 in the patent, asphere |
| 4 | 4.002 | 0.6365 | 1.54 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -22.2421 | 0.033 | air | 4 in the patent, asphere |
| 6 | 8.1544 | 0.253 | 1.67 / 19.4 | 5 in the patent, element 3, asphere |
| 7 | 3.4149 | 0.553 | air | 6 in the patent, asphere |
| 8 | -48.7489 | 0.6963 | 1.73 / 38.9 | 7 in the patent, element 4, asphere |
| 9 | -52.9433 | 0.3369 | air | 8 in the patent, asphere |
| 10 | 2.3729 | 0.5665 | 1.54 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 3.5264 | 0.4163 | air | 10 in the patent, asphere |
| 12 | 2.0783 | 0.5485 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.3744 | 0.4035 | air | 12 in the patent, asphere |
| 14 | infinity | 0.121 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.621 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -11.0337 | 0.080647 | -0.06286 | 0.037813 | -0.01671 | 0.0037472 | -0.00030845 |  |  |  |
| 3 | -10.0974 | -0.02537 | -0.01229 | -8.8443e-05 | 0.004851 | -0.0019732 | 0.0002875 |  |  |  |
| 4 | -24.1958 | 0.003362 | -0.033 | 0.006632 | 0.009794 | -0.004816 | 0.00062339 |  |  |  |
| 5 | -68.0044 | 0.023566 | -0.0923 | 0.076472 | -0.03381 | 0.0076956 | -0.00071581 |  |  |  |
| 6 | -60.0921 | 0.01984 | -0.06996 | 0.050024 | -0.02193 | 0.0065258 | -0.00080972 |  |  |  |
| 7 | -6.292 | -0.00459 | 0.011107 | -0.025961 | 0.021106 | -0.007388 | 0.0012471 |  |  |  |
| 8 | -27.2177 | -0.03352 | 0.019847 | -0.024186 | 0.019524 | -0.011149 | 0.0034337 | -0.0004 |  |  |
| 9 | 8 | -0.07761 | 0.030816 | -0.015553 | 0.007069 | -0.002493 | 0.00052021 | -4e-05 |  |  |
| 10 | 0 | -0.09005 | 0.003804 | 0.01495 | -0.04767 | 0.046048 | -0.02365 | 0.006683 | -0.00096 | 5.4802e-05 |
| 11 | 0 | -0.08213 | 0.10099 | -0.11885 | 0.076254 | -0.030789 | 0.007937 | -0.00125 | 0.000109 | -3.9776e-06 |
| 12 | -0.6531 | -0.39885 | 0.20695 | -0.09423 | 0.037231 | -0.010412 | 0.001868 | -0.0002 | 1.23e-05 | -3.1715e-07 |
| 13 | -3.7621 | -0.18273 | 0.10102 | -0.04186 | 0.012003 | -0.0022094 | 0.000249 | -1.6e-05 | 5.15e-07 | -5.3624e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.73 | mm | 0.031 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Real rays leave a blur of 0.02 to 0.2 mm that grows with the field. No single wrong number
  explains it.
- Focal length: the table gives 4.757 mm and the patent prints 4.73. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
