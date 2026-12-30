# Miniature camera lens, 4 elements, 2.79 mm

- lens: US11768353B2/embodiment-7
- source: US11768353B2
- example: Embodiment 7, in text.md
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
| 1 | infinity | -0.0793 | air | 0 in the patent, stop |
| 2 | 1.6995 | 0.7269 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 300 | 0.2976 | air | 2 in the patent, asphere |
| 4 | 6.6442 | 0.2345 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4541 | 0.2454 | air | 4 in the patent, asphere |
| 6 | -30 | 0.7964 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.655 | 0.03 | air | 6 in the patent, asphere |
| 8 | -76.7303 | 0.4166 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.6708 | 0.5214 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3494 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.2493 | -0.0614 | 0.51543 | -8.4203 | 73.313 | -392.47 | 1299.9 | -2592.7 | 2849.6 | -1325 |
| 3 | 99 | -0.23067 | 0.91841 | -8.2506 | 46.62 | -171.77 | 405.67 | -583.97 | 461.77 | -152.31 |
| 4 | -96.6582 | -0.68263 | 2.7823 | -12.456 | 32.745 | -32.021 | -54.505 | 207.51 | -247.07 | 107.79 |
| 5 | 4.5708 | -0.79409 | 3.1718 | -12.356 | 34.655 | -67.986 | 93.302 | -84.608 | 45.036 | -10.578 |
| 6 | -99 | -0.29987 | 0.43942 | 1.0472 | -11.629 | 43.561 | -94.601 | 121.55 | -84.538 | 24.379 |
| 7 | -1.0615 | 0.8239 | -3.123 | 10.537 | -26.375 | 45.58 | -52.234 | 37.508 | -15.126 | 2.5943 |
| 8 | -99 | -0.46637 | 0.80965 | -0.93459 | 0.53748 | 0.015687 | -0.19806 | 0.10939 | -0.025688 | 0.0023215 |
| 9 | -5.5315 | -0.25778 | 0.33631 | -0.33212 | 0.21671 | -0.092258 | 0.025115 | -0.0041428 | 0.00036571 | -1.2469e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.034 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 2.761 mm and the patent prints 2.79. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
