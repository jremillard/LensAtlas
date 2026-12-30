# Zoom lens, 7 elements, 6.78 to 19.33 mm, f/1.96 to 3.71

- lens: US7626768B2/embodiment-21
- source: US7626768B2
- example: Embodiment 21, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.78 to 19.33
- f_number: 1.96 to 3.71
- half_field_deg: 34.62 to 13.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 6 aspheric surfaces. The focal length is 6.78 to 19.33 mm at f/1.96 to 3.71, with
a half field of 34.62 to 13.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.78 | 1.96 | 34.62 | 11.77 | 7.74 | 0.8 | 0.505353 |
| 2 | 11.45 | 2.59 | 21.795 | 5.18 | 10.13 | 2.44 | 0.496701 |
| 3 | 19.33 | 3.71 | 13.395 | 1.15 | 14.95 | 4.14 | 0.508354 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.346 | 1.2 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 6.706 | 2.92 | air | asphere |
| 3 | 9.22 | 1.65 | 1.80518 / 25.46 | element 2 |
| 4 | 22.664 | 1.53 | air |  |
| 5 | -10.558 | 0.6 | 1.713 / 53.93 | element 3 |
| 6 | -239.406 | d6 | air |  |
| 7 | 6.127 | 2.64 | 1.5924 / 68.3 | element 4, asphere |
| 8 | -17.843 | 0.1 | air | asphere |
| 9 | 9.432 | 0.6 | 1.84666 / 23.78 | element 5 |
| 10 | 5.43 | 2.72 | air |  |
| 11 | -21.877 | 1.3 | 1.497 / 81.61 | element 6 |
| 12 | -7.458 | d12 | air |  |
| 13 | -18.253 | 0.8 | 1.60717 / 29 | element 7, asphere |
| 14 | -46.532 | d14 | air | asphere |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.20467E-03 | -3.77105E-05 | 8.31782E-07 | -9.81491E-09 | 5.46771E-11 |
| 2 | 0 | 1.341E-03 | -3.05456E-05 | -1.6228E-07 | 2.33953E-08 | -2.23641E-10 |
| 7 | 0 | -5.13225E-04 | -2.99283E-06 | 7.30923E-08 | -4.31509E-09 | 0 |
| 8 | 0 | 6.5362E-04 | -3.25133E-06 | 1.51177E-07 | 0 | 0 |
| 13 | 0 | -2.03194E-03 | -2.81251E-04 | 2.90448E-05 | -8.59119E-07 | -3.68943E-09 |
| 14 | 0 | -2.55278E-03 | -1.49009E-04 | 1.67952E-05 | -4.93972E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.78 | mm | 0.0271 | printed | lens table of Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 11.45 | mm | 0.0458 | printed | lens table of Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 19.33 | mm | 0.0773 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
