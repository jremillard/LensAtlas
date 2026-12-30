# Miniature camera lens, 4 elements, 1.8 mm, f/1.13

- lens: US11971521B2/example-3
- source: US11971521B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.8
- f_number: 1.13
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.8 mm at f/1.13, with a half field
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
| 1 | infinity | 0.0274 | air | 0 in the patent, stop |
| 2 | 1.71 | 0.3298 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.53 | 0.1695 | air | 2 in the patent, asphere |
| 4 | -5.6 | 0.4813 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -0.833 | 0.03 | air | 4 in the patent, asphere |
| 6 | 16.6086 | 0.5956 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.3629 | 0.3042 | air | 6 in the patent, asphere |
| 8 | 1.2771 | 0.33 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 2.49 | 0.4182 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.2265 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -21.9554 | 0.21907 | -3.2173 | 25.939 | -160.8 | 613.6 | -1425.8 | 1957.3 | -1457 | 453.94 |
| 3 | -82.8705 | 1.3184 | -14.621 | 80.873 | -299.77 | 716.41 | -1086.2 | 1010.2 | -525.11 | 116.64 |
| 4 | -99 | -0.64539 | 0.2315 | 5.3091 | -23.339 | 52.01 | -64.903 | 45.161 | -16.224 | 2.3126 |
| 5 | -4.3224 | -0.078 | -0.043786 | -1.3352 | 10.97 | -28.672 | 37.574 | -27.131 | 10.326 | -1.6172 |
| 6 | -99 | 0.85573 | -1.5418 | 2.7713 | -4.1868 | 4.7602 | -3.8805 | 2.1664 | -0.74721 | 0.11851 |
| 7 | -4.3848 | -0.22313 | 0.099351 | 2.8969 | -11.798 | 25.579 | -33.244 | 25.687 | -10.917 | 1.969 |
| 8 | -2.263 | 0.10339 | 0.7062 | -6.1577 | 20.661 | -40.226 | 47.161 | -32.653 | 12.245 | -1.91 |
| 9 | -2.5872 | 0.63495 | -1.5747 | 3.3558 | -6.1184 | 7.3142 | -5.3268 | 2.2607 | -0.50659 | 0.045243 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.027 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -74.97 | mm | 0.6 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.49 | mm | 0.0119 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.86 | mm | 0.0229 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.74 | mm | 0.0299 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.824 mm and the patent prints 1.80. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
