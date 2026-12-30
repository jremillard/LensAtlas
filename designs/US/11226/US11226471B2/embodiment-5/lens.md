# Wide-angle lens, 5 elements, 2.34 mm

- lens: US11226471B2/embodiment-5
- source: US11226471B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.34
- f_number: not given
- half_field_deg: 58.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly". It has
5 elements and 7 aspheric surfaces. The focal length is 2.34 mm, with a half field of 58.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 58.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.193 | 1.0041 | 1.53 / 55.8 | element 1 |
| 2 | 1.6409 | 1.3855 | air |  |
| 3 | infinity | 0.0535 | air | stop in the patent, stop |
| 4 | 6.2758 | 2.1493 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | -6.8984 | 0.05 | air | 4 in the patent, asphere |
| 6 | 2.716 | 0.4456 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | 3.2743 | 0.7709 | air | 6 in the patent, asphere |
| 8 | 3.5257 | 0.7454 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -29.3362 | 0.0728 | air | 8 in the patent, asphere |
| 10 | 3.0028 | 1.746 | 1.62 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 4.2436 | 0.827 | air | 10 in the patent |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.5399 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.1619E-02 | 7.3113E-03 | -4.9049E-03 | 7.9842E-04 | -4.5532E-14 | -1.0883E-15 | -2.7234E-17 |
| 5 | 0 | -1.9859E-02 | -4.6259E-03 | 1.558E-03 | -2.2089E-04 | 3.7275E-06 | -1.0885E-15 | -2.7236E-17 |
| 6 | 0 | -8.9321E-03 | -4.3339E-04 | -9.7024E-06 | -3.9444E-05 | -1.0257E-07 | -2.6512E-07 | -2.7215E-17 |
| 7 | 0 | -2.9512E-03 | 9.8659E-06 | -1.7126E-04 | -3.4165E-05 | 5.0359E-07 | 9.2698E-08 | -2.7307E-17 |
| 8 | 0 | 6.2035E-04 | -1.7352E-03 | -6.1179E-05 | -2.0162E-05 | 1.7676E-06 | 9.1516E-08 | -2.7386E-17 |
| 9 | 0 | 6.6532E-03 | -6.0848E-04 | -1.273E-04 | 2.0161E-05 | -4.7935E-07 | 4.1997E-08 | -2.6684E-17 |
| 10 | 0 | -1.8662E-02 | 9.7676E-04 | 1.6342E-04 | -1.5844E-05 | -8.1029E-07 | 1.8927E-08 | -3.6774E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.34 | mm | 0.00936 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
