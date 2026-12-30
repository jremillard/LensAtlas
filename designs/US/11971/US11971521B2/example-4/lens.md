# Miniature camera lens, 4 elements, 1.79 mm, f/1.13

- lens: US11971521B2/example-4
- source: US11971521B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.79
- f_number: 1.13
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.79 mm at f/1.13, with a half field
of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0553 | air | 0 in the patent, stop |
| 2 | 1.71 | 0.335 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.53 | 0.1693 | air | 2 in the patent, asphere |
| 4 | -5.6 | 0.4779 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -0.7676 | 0.03 | air | 4 in the patent, asphere |
| 6 | -9.9995 | 0.607 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.4401 | 0.2823 | air | 6 in the patent, asphere |
| 8 | 1.3024 | 0.33 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 2.6999 | 0.4249 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.2329 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -18.901 | 0.16515 | -2.8107 | 24.39 | -157.18 | 606.25 | -1403.8 | 1901.3 | -1388 | 423.4 |
| 3 | -82.2118 | 1.2627 | -14.353 | 79.736 | -299.89 | 723.73 | -1099.7 | 1017.6 | -522.42 | 113.85 |
| 4 | -37.2199 | -0.65812 | -0.53763 | 9.4286 | -36.454 | 79.305 | -100.26 | 72.44 | -27.73 | 4.3608 |
| 5 | -4.2255 | -0.077158 | -0.086768 | -2.3077 | 17.28 | -43.872 | 56.516 | -40.207 | 15.088 | -2.3334 |
| 6 | -93.9814 | 1.0596 | -2.134 | 4.2989 | -7.1771 | 8.7584 | -7.3578 | 4.0315 | -1.3011 | 0.18717 |
| 7 | -4.4313 | -0.17835 | -0.43507 | 5.1302 | -17.392 | 34.367 | -41.753 | 30.527 | -12.352 | 2.1292 |
| 8 | -1.9079 | 0.20745 | 0.12863 | -3.9316 | 15.041 | -31.115 | 37.692 | -26.559 | 10.046 | -1.5718 |
| 9 | -10.4363 | 0.74256 | -1.5947 | 3.3004 | -6.3527 | 8.04 | -6.1614 | 2.7582 | -0.66056 | 0.06488 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.79 | mm | 0.034 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -77.06 | mm | 0.616 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.35 | mm | 0.0108 | printed | lens table of Example 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.35 | mm | 0.0188 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.64 | mm | 0.0291 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.82 mm and the patent prints 1.79. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding, the same for all
  lenses of this maker in the collection part, every printed focal length follows within about 0.2
  %.
