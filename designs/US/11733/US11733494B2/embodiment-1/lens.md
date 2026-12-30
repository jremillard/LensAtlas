# Miniature camera lens, 6 elements, 4.754 mm, f/1.65

- lens: US11733494B2/embodiment-1
- source: US11733494B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.754
- f_number: 1.65
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.754 mm at f/1.65, with a half
field of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.628 | air | stop |
| 2 | 1.887 | 0.84 | 1.5267 / 76.6 | 1 in the patent, element 1, asphere |
| 3 | 5.991 | 0.185 | air | 2 in the patent, asphere |
| 4 | 4.801 | 0.28 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.517 | 0.418 | air | 4 in the patent, asphere |
| 6 | 70.648 | 0.437 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 21.926 | 0.15 | air | 6 in the patent, asphere |
| 8 | 5.331 | 0.36 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 4.759 | 0.364 | air | 8 in the patent, asphere |
| 10 | 6.52 | 0.779 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | -2.252 | 0.38 | air | 10 in the patent, asphere |
| 12 | -4.685 | 0.48 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 2.04 | 0.405 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.402 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.27157 | 0.0039175 | 0.0063638 | -0.013697 | 0.025113 | -0.029388 | 0.021977 | -0.010174 | 0.002659 | -0.00030691 |
| 3 | 12.491 | -0.034572 | 0.0033043 | 0.026891 | -0.08139 | 0.12086 | -0.10548 | 0.053925 | -0.014988 | 0.0017424 |
| 4 | 11.703 | -0.072713 | 0.024244 | -0.021859 | 0.091397 | -0.19528 | 0.23018 | -0.15648 | 0.05742 | -0.0088787 |
| 5 | 6.29 | -0.056072 | 0.046068 | -0.18241 | 0.64339 | -1.2789 | 1.5086 | -1.047 | 0.3916 | -0.062034 |
| 6 | 70.184 | -0.046658 | 0.039825 | -0.17523 | 0.31411 | -0.36384 | 0.24668 | -0.07866 | 0.00464 | 0.0044035 |
| 7 | 62.898 | -0.11241 | 0.081077 | -0.045446 | -0.12846 | 0.25491 | -0.22525 | 0.11657 | -0.034226 | 0.0043801 |
| 8 | -51.689 | -0.15418 | 0.078907 | -0.010288 | -0.039723 | -0.01967 | 0.08403 | -0.061833 | 0.018786 | -0.002126 |
| 9 | -96.387 | -0.051314 | -0.11309 | 0.23863 | -0.28963 | 0.18402 | -0.074649 | 0.017628 | -0.0022464 | 0.00011985 |
| 10 | -93.011 | 0.040608 | -0.077681 | 0.0822 | -0.059582 | 0.027765 | -0.0082795 | 0.0015003 | -0.00014816 | 6.07e-06 |
| 11 | -2.3071 | 0.073035 | -0.060279 | 0.046018 | -0.020373 | 0.0050338 | -0.00073038 | 6.1032e-05 | -2.7049e-06 | 5.0036e-08 |
| 12 | 0.1047 | -0.11836 | 0.044765 | -0.0062806 | 0.00038472 | -1.0569e-05 | 1.2557e-05 | -1.8145e-06 | 1.1702e-07 | -2.8708e-09 |
| 13 | -9.8866 | -0.080703 | 0.039553 | -0.014935 | 0.0040219 | -0.00073232 | 9.2067e-05 | -6.9035e-06 | 2.866e-07 | -3.0174e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.754 | mm | 0.019 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.628 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
- Real rays do not come to a focus off the axis (blur about 0.1 mm), while other embodiments of the
  patent are sharp. Some aspheric terms are probably misprinted in the text; a page image is needed
  to find them.
