# Miniature camera lens, 4 elements, 1.88 mm, f/1.13

- lens: US11971521B2/example-1
- source: US11971521B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.88
- f_number: 1.13
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.88 mm at f/1.13, with a half field
of 40.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0778 | air | 0 in the patent, stop |
| 2 | 1.5715 | 0.2922 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.2365 | 0.0989 | air | 2 in the patent, asphere |
| 4 | 1.1294 | 0.4031 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.0414 | 0.2789 | air | 4 in the patent, asphere |
| 6 | -1.7798 | 0.4669 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | -11.7739 | 0.08 | air | 6 in the patent, asphere |
| 8 | 0.6075 | 0.3285 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 0.9712 | 0.3309 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4706 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -13.8482 | 0.23283 | -1.1727 | 7.4559 | -50.712 | 225.82 | -605.1 | 939.86 | -780.01 | 267.19 |
| 3 | -17.6665 | 0.45588 | -4.3777 | 14.45 | -29.451 | 15.319 | 77.591 | -190.35 | 175.06 | -59.463 |
| 4 | -13.8654 | 0.93285 | -5.8615 | 28.856 | -121.81 | 349.5 | -663.23 | 807.84 | -571.86 | 177.45 |
| 5 | -0.1462 | 0.2397 | -0.80595 | 4.4129 | -26.405 | 73.432 | -111.05 | 95.883 | -44.882 | 8.9482 |
| 6 | -15.3806 | 0.019934 | -1.2155 | 8.1722 | -29.215 | 57.375 | -62.617 | 37.025 | -10.273 | 0.78009 |
| 7 | 7.3531 | -2.7853 | 13.881 | -52.274 | 140.78 | -260.36 | 318.74 | -243.82 | 104.78 | -19.171 |
| 8 | -4.2905 | -0.3497 | 2.7239 | -14.771 | 45.362 | -87.73 | 108.25 | -82.882 | 35.965 | -6.7961 |
| 9 | -1.3241 | 0.2852 | -2.7765 | 7.3267 | -11.748 | 12.02 | -7.8191 | 3.0937 | -0.66945 | 0.059245 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.028 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -15.76 | mm | 0.126 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.35 | mm | 0.0188 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.05 | mm | 0.0324 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.905 mm and the patent prints 1.88. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
