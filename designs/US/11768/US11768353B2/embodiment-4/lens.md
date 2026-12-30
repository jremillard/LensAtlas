# Miniature camera lens, 4 elements, 2.79 mm

- lens: US11768353B2/embodiment-4
- source: US11768353B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.79
- f_number: not given
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.79 mm, with a half field of 40.4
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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0718 | air | 0 in the patent, stop |
| 2 | 1.6345 | 0.604 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -14.9384 | 0.2492 | air | 2 in the patent, asphere |
| 4 | 74.4504 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.9219 | 0.283 | air | 4 in the patent, asphere |
| 6 | -3.3586 | 0.821 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.7329 | 0.03 | air | 6 in the patent, asphere |
| 8 | 2.72 | 0.4308 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6157 | 0.5459 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3716 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.07184 | 0.32294 | -6.4953 | 58.2 | -318.42 | 1064.4 | -2128.6 | 2336.3 | -1082.1 |
| 3 | 0 | -0.23279 | -0.36678 | 6.0063 | -56.716 | 304.5 | -970.3 | 1822.4 | -1864.8 | 801.84 |
| 4 | 0 | -0.39331 | 0.46935 | -2.6373 | 17.113 | -59.003 | 135.33 | -204.85 | 182.35 | -71.497 |
| 5 | 16.8661 | -0.2361 | 0.4384 | -3.4561 | 23.156 | -88.628 | 213.37 | -315.1 | 258.74 | -90.032 |
| 6 | 9.595 | 0.094432 | -0.2445 | -0.069304 | -3.4803 | 28.901 | -93.488 | 156.58 | -134.2 | 46.362 |
| 7 | -1 | 0.76218 | -2.5214 | 7.0147 | -15.154 | 23.535 | -24.858 | 16.818 | -6.5094 | 1.0852 |
| 8 | 0 | -0.43252 | 0.23437 | 0.010013 | -0.08651 | 0.054692 | -0.012903 | -0.0014746 | 0.0012591 | -0.00016513 |
| 9 | -4.4314 | -0.23096 | 0.20909 | -0.14778 | 0.07559 | -0.026606 | 0.0058399 | -0.00063677 | 4.8036e-06 | 3.5313e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.035 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.76 mm and the patent prints 2.79. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding, the same for all
  lenses of this maker in the collection part, every printed focal length follows within about 0.2
  %.
