# Miniature camera lens, 2 elements, 2.8 mm

- lens: US6650485B2/embodiment-3
- source: US6650485B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens". It has
2 elements and 4 aspheric surfaces. The focal length is 2.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | 4.1399 | 2.54477 | 1.531029 / 55.5 | element 1, asphere |
| 3 | -1.2428 | 0.87945 | air | asphere |
| 4 | -0.4995 | 1.15749 | 1.531029 / 55.5 | element 2, asphere |
| 5 | -0.6035 | 0 | air | asphere |
| 6 | infinity | 0.3 | 1.516312 / 64.2 |  |
| 7 | infinity | 0.74984 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -17.7875 | 6.3491E-03 | -5.539E-03 | 3.1005E-06 | 5.7561E-07 |
| 3 | -1.9488 | -3.4059E-02 | -1.6547E-04 | -5.2245E-07 | -1.3727E-09 |
| 4 | -1.4916 | 1.5323E-02 | 7.4362E-05 | 2.4722E-07 | 6.9822E-10 |
| 5 | -1.755 | 3.1674E-02 | 4.9464E-04 | 2.5648E-05 | 3.1273E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it on the object side of the first lens, and the tables of the other
  embodiments mark surface 1.
