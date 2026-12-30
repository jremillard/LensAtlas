# Miniature camera lens, 7 elements, 6.63 mm

- lens: US11598934B2/example-3
- source: US11598934B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.63
- f_number: not given
- half_field_deg: 43.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including seven lenses of +−++−+−, +−+−−+−, +−−+−+−, +−−−−+−or +−+−++− refractive powers".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.63 mm, with a half field of 43.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7151 | air | 0 in the patent, stop |
| 2 | 2.3295 | 0.9125 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 11.0849 | 0.0331 | air | 2 in the patent, asphere |
| 4 | 8.9971 | 0.31 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.3726 | 0.3615 | air | 4 in the patent, asphere |
| 6 | 59.0376 | 0.31 | 1.68 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 38.4232 | 0.2371 | air | 6 in the patent, asphere |
| 8 | 40.0039 | 0.4718 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -141.091 | 0.5947 | air | 8 in the patent, asphere |
| 10 | 11.0057 | 0.47 | 1.57 / 37.3 | 9 in the patent, element 5, asphere |
| 11 | 7.2344 | 0.4827 | air | 10 in the patent, asphere |
| 12 | 4.4326 | 0.7613 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -36.2233 | 0.871 | air | 12 in the patent, asphere |
| 14 | -3.9719 | 0.68 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 6.5641 | 0.2978 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.4965 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0341 | -0.00085 | 0.005819 | -0.01097 | 0.013712 | -0.01098 | 0.005646 | -0.00181 | 0.000329 | -2.6142e-05 |
| 3 | 4.5142 | -0.0067 | 5.47e-05 | 0.020437 | -0.03536 | 0.031864 | -0.01729 | 0.005672 | -0.00103 | 7.9843e-05 |
| 4 | 16.7345 | -0.00875 | 0.003939 | 0.011375 | -0.01941 | 0.014815 | -0.00585 | 0.001096 | -3.1e-05 | -1.2422e-05 |
| 5 | 2.8238 | 0.000313 | -0.0063 | 0.034322 | -0.07751 | 0.10425 | -0.0865 | 0.043629 | -0.01223 | 0.0014678 |
| 6 | 99 | -0.01364 | -0.0007 | 0.00172 | -0.01051 | 0.021633 | -0.02313 | 0.014065 | -0.00456 | 0.00061403 |
| 7 | -99 | -0.01389 | 0.005891 | -0.00667 | 0.0069 | -0.00212 | -0.00126 | 0.001721 | -0.00069 | 9.6779e-05 |
| 8 | -81.2473 | -0.02542 | 0.006175 | -0.00685 | 0.000489 | 0.005967 | -0.0062 | 0.003003 | -0.00071 | 6.5751e-05 |
| 9 | 99 | -0.0281 | 0.009743 | -0.01351 | 0.011947 | -0.00826 | 0.00404 | -0.00127 | 0.000227 | -1.7256e-05 |
| 10 | -20.4879 | -0.04677 | 0.009667 | 0.001496 | -0.00387 | 0.001533 | -0.00019 | -3.4e-05 | 1.25e-05 | -9.95e-07 |
| 11 | -29.1902 | -0.05158 | 0.008206 | 0.001362 | -0.00163 | 0.00046 | -4.8e-05 | -5.1e-07 | 4.12e-07 | -2.0283e-08 |
| 12 | 0.0445 | -0.01051 | -0.00746 | 0.002309 | -0.00056 | 9.37e-05 | -9.3e-06 | 5.2e-07 | -1.5e-08 | 1.7775e-10 |
| 13 | -64.866 | 0.024527 | -0.01081 | 0.001569 | -4e-05 | -2.2e-05 | 3.83e-06 | -3e-07 | 1.2e-08 | -1.9255e-10 |
| 14 | -1.0013 | -0.02314 | 0.002743 | 0.000497 | -0.00013 | 1.22e-05 | -6.4e-07 | 1.96e-08 | -3.3e-10 | 2.3178e-12 |
| 15 | -41.0929 | -0.01802 | 0.001205 | 0.000221 | -6e-05 | 6.2e-06 | -3.5e-07 | 1.15e-08 | -2e-10 | 1.5334e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.63 | mm | 0.13 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.52 mm and the patent prints 6.63. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding, the same for all
  lenses of this maker in the collection part, every printed focal length follows within about 0.2
  %.
