# Miniature camera lens, 6 elements, 3.79 mm

- lens: US11846756B2/embodiment-7
- source: US11846756B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: not given
- half_field_deg: 39.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.79 mm, with a half field of 39.45
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0382 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.692 | 0.4239 | 1.54 / 56.1 | element 1, asphere |
| 2 | 3.5326 | 0.05 | air | asphere |
| 3 | 3.8648 | 0.4575 | 1.54 / 56.1 | element 2, asphere |
| 4 | 7.4922 | 0.03 | air | asphere |
| 5 | 3.6972 | 0.2761 | 1.67 / 19.2 | element 3, asphere |
| 6 | 3.3426 | 0.4079 | air | asphere |
| 7 | 65.0842 | 0.3629 | 1.54 / 56.1 | element 4, asphere |
| 8 | -200 | 0.3413 | air | asphere |
| 9 | 3.2844 | 0.406 | 1.56 / 44.9 | element 5, asphere |
| 10 | -17.9017 | 0.443 | air | asphere |
| 11 | -4.473 | 0.3 | 1.54 / 56.1 | element 6, asphere |
| 12 | 1.939 | 0.0948 | air | asphere |
| 13 | infinity | 0.105 | 1.52 / 64.2 |  |
| 14 | infinity | 0.5636 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20.2203 | 0.43861 | -1.3843 | 3.3844 | -6.7926 | 9.315 | -8.4576 | 5.0863 |
| 2 | 3.8686 | -0.18382 | -0.23998 | -0.19251 | 2.7374 | -4.8959 | 3.3553 | -0.20774 |
| 3 | 2.6457 | -0.071435 | -0.089155 | -0.59361 | 4.0035 | -6.116 | 2.3463 | 2.7121 |
| 4 | 37.2456 | -0.36386 | 0.5317 | -0.28107 | -0.89914 | 3.719 | -7.1188 | 7.192 |
| 5 | -22.5611 | -0.35343 | 0.39325 | -0.060346 | -0.50004 | 1.216 | -1.7518 | 1.3597 |
| 6 | 4.5546 | -0.12255 | 0.10238 | -0.40207 | 2.347 | -6.4046 | 9.5844 | -7.5049 |
| 7 | -100 | -0.13144 | 0.15073 | -1.6238 | 7.6618 | -21.279 | 35.527 | -35.405 |
| 8 | 99 | -0.15914 | -0.14439 | 0.36794 | -0.10715 | -1.2714 | 2.8404 | -2.8224 |
| 9 | -7.2004 | -0.017312 | -0.32563 | 0.26278 | 0.27058 | -0.99618 | 1.1137 | -0.63174 |
| 10 | 76.5289 | 0.071347 | -0.44214 | 0.5722 | -0.377 | 0.10854 | 0.011524 | -0.016827 |
| 11 | -0.015 | -0.46304 | 0.0079271 | 0.76164 | -0.8995 | 0.51977 | -0.17435 | 0.034556 |
| 12 | -0.9607 | -0.52552 | 0.45763 | -0.22362 | 0.060273 | -0.0070041 | -5.9069E-04 | 2.9645E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.9258 | 0.35769 |
| 2 | -0.85223 | 0.31562 |
| 3 | -3.0487 | 0.88888 |
| 4 | -3.6844 | 0.76327 |
| 5 | -0.39992 | 0 |
| 6 | 2.4686 | 0 |
| 7 | 19.406 | -4.492 |
| 8 | 1.3976 | -0.27684 |
| 9 | 0.18595 | -0.022595 |
| 10 | 0.0042591 | -3.6544E-04 |
| 11 | -0.0037654 | 1.7429E-04 |
| 12 | -3.5373E-05 | 1.4827E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.77013). The
  patent means something else, or the number was misread.
- K of surface 2: the file had 0. The patent prints 3.8686.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
