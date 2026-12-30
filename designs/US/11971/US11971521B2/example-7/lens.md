# Miniature camera lens, 4 elements, 1.78 mm, f/1.13

- lens: US11971521B2/example-7
- source: US11971521B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.78
- f_number: 1.13
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.78 mm at f/1.13, with a half field
of 41.7 degrees.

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
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0582 | air | 0 in the patent, stop |
| 2 | 1.4305 | 0.2169 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.1587 | 0.1109 | air | 2 in the patent, asphere |
| 4 | 1.0213 | 0.4204 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 1.4049 | 0.2402 | air | 4 in the patent, asphere |
| 6 | 50 | 0.5207 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.4017 | 0.0808 | air | 6 in the patent, asphere |
| 8 | 0.4533 | 0.3368 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 0.955 | 0.3526 | air | 8 in the patent, asphere |
| 10 | infinity | 0.22 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4706 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -8.6391 | 0.059227 | -0.51047 | 10.064 | -69.246 | 261.02 | -587.98 | 783.78 | -569.19 | 171.64 |
| 3 | -25.2677 | 0.59878 | -7.9692 | 46.585 | -176.77 | 440.39 | -711.4 | 711.47 | -398.34 | 94.338 |
| 4 | -5.1297 | -0.27231 | 0.50512 | -7.824 | 35.799 | -100.03 | 180.26 | -203.17 | 127.74 | -33.072 |
| 5 | -30.2415 | 1.0279 | -4.6251 | 12.796 | -28.771 | 50.656 | -63.759 | 50.755 | -22.284 | 4.0722 |
| 6 | -99 | 0.023215 | 1.0923 | -6.8997 | 24.556 | -56.248 | 83.827 | -77.512 | 39.787 | -8.5677 |
| 7 | -76.3521 | -3.0912 | 13.425 | -44.516 | 107.54 | -180.1 | 199.9 | -137.55 | 52.17 | -8.1419 |
| 8 | -4.9727 | 1.0565 | -5.3786 | 14.552 | -29.684 | 45.192 | -48.154 | 33.073 | -12.976 | 2.1926 |
| 9 | -0.8635 | 1.0946 | -6.7129 | 16.618 | -25.851 | 26.631 | -18.153 | 7.876 | -1.9704 | 0.21627 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.035 | printed | lens table of Example 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -16.01 | mm | 0.128 | printed | lens table of Example 7 in text.md |
| f_element2 | focal length of element 2 in air |  | 4.14 | mm | 0.0331 | printed | lens table of Example 7 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.75 | mm | 0.022 | printed | lens table of Example 7 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.08 | mm | 0.00864 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.811 mm and the patent prints 1.78. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
