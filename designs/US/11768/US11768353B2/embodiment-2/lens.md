# Miniature camera lens, 4 elements, 2.68 mm

- lens: US11768353B2/embodiment-2
- source: US11768353B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.68
- f_number: not given
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.68 mm, with a half field of 40.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1454 | air | 0 in the patent, stop |
| 2 | 1.4679 | 0.7464 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -500 | 0.1915 | air | 2 in the patent, asphere |
| 4 | -4.1753 | 0.2309 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -75.5084 | 0.2311 | air | 4 in the patent, asphere |
| 6 | -2.4084 | 0.7565 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7069 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.2354 | 0.474 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6694 | 0.4195 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4901 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.011334 | -0.19665 | 1.7689 | -10.368 | 27.344 | -0.66545 | -179.17 | 400.38 | -284.84 |
| 3 | 0 | -0.18269 | -1.0389 | 12.587 | -102.93 | 496.1 | -1462.4 | 2606.2 | -2580 | 1090.1 |
| 4 | -45.942 | -0.41786 | 0.26049 | -4.6591 | 34.354 | -152.75 | 427.83 | -697.85 | 600.47 | -207.54 |
| 5 | -99 | -0.030945 | -0.39126 | 3.0912 | -15.319 | 53.514 | -122.53 | 176.57 | -145.67 | 52.399 |
| 6 | 2.9022 | 0.13234 | -0.21581 | -0.71281 | 6.8809 | -24.342 | 51.371 | -69.75 | 56.711 | -21.395 |
| 7 | -0.9023 | 0.63175 | -1.817 | 5.123 | -10.852 | 16.148 | -15.885 | 9.9606 | -3.6619 | 0.60404 |
| 8 | -21.9879 | -0.35783 | 0.43261 | -0.43354 | 0.37636 | -0.22898 | 0.089309 | -0.021302 | 0.0028379 | -0.0001621 |
| 9 | -4.9413 | -0.21223 | 0.22278 | -0.193 | 0.12142 | -0.053353 | 0.015794 | -0.0029766 | 0.00032043 | -1.4938e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.03 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.706 mm and the patent prints 2.68. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
