# Miniature camera lens, 6 elements, 6.12 mm

- lens: US11630283B2/embodiment-1-lens-table-5
- source: US11630283B2
- example: Embodiment 1 lens table 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.12
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.12 mm.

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
- Field: image heights up to 3.07.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | 0 in the patent, stop |
| 2 | 1.949 | 0.8907 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -17.5716 | 0.1 | air | 2 in the patent, asphere |
| 4 | 33.0756 | 0.2531 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.9187 | 0.6089 | air | 4 in the patent, asphere |
| 6 | 9.4493 | 0.6102 | 1.54 / 55.7 | 5 in the patent, element 3, asphere |
| 7 | 3.9755 | 0.3189 | air | 6 in the patent, asphere |
| 8 | 5.1142 | 0.2929 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 5.7298 | 0.7122 | air | 8 in the patent, asphere |
| 10 | 5.4922 | 0.4073 | 1.54 / 55.7 | 9 in the patent, element 5, asphere |
| 11 | 1.9817 | 0.4255 | air | 10 in the patent, asphere |
| 12 | 51.2933 | 0.7845 | 1.68 / 19.2 | 11 in the patent, element 6, asphere |
| 13 | -84.7835 | 0.1098 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.26 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.091 | -0.0029087 | -0.0020688 | 0.0088584 | -0.024016 | 0.032212 | -0.024094 | 0.01018 | -0.002246 | 0.00019905 |
| 3 | 100 | 0.024747 | -0.0028414 | -0.077278 | 0.19464 | -0.22635 | 0.14838 | -0.055807 | 0.011177 | -0.00092169 |
| 4 | -137.5802 | -0.0012248 | 0.022551 | -0.16669 | 0.42676 | -0.54662 | 0.40143 | -0.17142 | 0.039485 | -0.0037897 |
| 5 | 0 | -0.019833 | 0.051692 | -0.18888 | 0.47644 | -0.65938 | 0.53821 | -0.25857 | 0.067461 | -0.0073578 |
| 6 | 31.4689 | -0.010809 | -0.013721 | 0.13989 | -0.32508 | 0.4715 | -0.42876 | 0.2374 | -0.073132 | 0.096169 |
| 7 | 0 | -0.071208 | 0.054319 | -0.094906 | 0.2157 | -0.31269 | 0.2598 | -0.11867 | 0.023846 | -0.0005974 |
| 8 | 0 | -0.18671 | -0.047085 | 0.16715 | -0.38328 | 0.53299 | -0.3909 | 0.085814 | 0.043483 | -0.018387 |
| 9 | 0 | -0.16111 | 0.036584 | -0.031228 | 0.080878 | -0.074051 | 0.036326 | -0.014657 | 0.0072265 | -0.0017279 |
| 10 | 0 | -0.38636 | 0.34157 | 0.16165 | -2.0863 | 4.9103 | -6.1981 | 4.5338 | -1.5474 | -0.33768 |
| 11 | -1 | -0.41993 | 0.61245 | -0.7204 | 0.45021 | 0.062839 | -0.40832 | 0.41447 | -0.24391 | 0.095301 |
| 12 | 0 | -0.10646 | 0.11606 | 0.012272 | -0.16599 | 0.20754 | -0.14675 | 0.069409 | -0.023131 | 0.0055162 |
| 13 | 0 | -0.11571 | 0.12029 | -0.13345 | 0.14224 | -0.11458 | 0.06493 | -0.025943 | 0.0073845 | -0.0015015 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.12 | mm | 0.12 | printed | lens table of Embodiment 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.012 mm and the patent prints 6.12. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The printed aspheric terms end at the 20th order, but their contributions at the edge of the
  surfaces are still large and change their sign from one to the next: the higher terms are missing
  in the patent. Real rays focus only near the middle of the pupil or of the field; the outer rays
  can not be used.
