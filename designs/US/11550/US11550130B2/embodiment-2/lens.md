# Miniature camera lens, 8 elements, 2.96 mm, f/2.6

- lens: US11550130B2/embodiment-2
- source: US11550130B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.96
- f_number: 2.6
- half_field_deg: 37.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing module including six lenses of −+−++−, −+++−+, −++++−, −+++−− or +−+−++ refractive
powers". It has 8 elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/2.6, with a
half field of 37.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.242 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.597402597 | 1 | 1.911 / 35.26 | element 1 |
| 2 | infinity | 0.248 | air |  |
| 3 | infinity | -0.008 | air |  |
| 4 | 5.330243181 | 0.604 | 1.535 / 55.8 | element 2, asphere |
| 5 | -1.674750392 | 0.03 | air | asphere |
| 6 | infinity | 2.572 | 2.001 / 25.44 | element 3 |
| 7 | infinity | 0.25 | air | stop |
| 8 | 3.910517902 | 0.598 | 1.535 / 55.8 | element 4, asphere |
| 9 | 13.01885817 | 0.05 | air | asphere |
| 10 | 10.54145897 | 0.782 | 1.535 / 55.8 | element 5, asphere |
| 11 | -2.072042239 | 0.438 | air | asphere |
| 12 | -0.462939867 | 0.458 | 1.661 / 20.39 | element 6, asphere |
| 13 | -0.999163401 | 0.104 | air | asphere |
| 14 | 6.491685014 | 0.489 | 1.535 / 55.8 | element 7, asphere |
| 15 | -2.283209799 | 0.577 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.13 | element 8 |
| 17 | infinity | 0.438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -91.14486 | 0.03223118 | -0.1565256 | 0.1585834 | -0.1725854 |
| 5 | 1.544104 | 0.05395072 | -0.01289258 | 0.01964808 | -0.01779371 |
| 8 | 1.733703 | 0.0326911 | -0.00210947 | -0.002688239 | 0.0003903151 |
| 9 | 40.6452 | -0.001797208 | -0.01691725 | 0.01145517 | -0.002249406 |
| 10 | 41.33599 | -0.001416176 | -0.03321817 | 0.01450439 | -0.0005159378 |
| 11 | -9.889533 | -0.08172352 | 0.1155855 | -0.06586687 | 0.013273 |
| 12 | -1.936349 | 0.1469856 | -0.0503061 | 0.01426986 | -0.002578291 |
| 13 | -2.455257 | 0.2343976 | -0.09420419 | -0.002997763 | 0.01097607 |
| 14 | 13.64118 | -0.4997522 | 0.4901576 | -0.2468734 | 0.04912982 |
| 15 | -1.996946 | -0.3131254 | 0.2837742 | -0.08930753 | 0.0103388 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
