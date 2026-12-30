# Miniature camera lens, 5 elements, 5.624 mm

- lens: US7710665B2/embodiment-14
- source: US7710665B2
- example: Embodiment 14, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.624
- f_number: not given
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging optical
system". It has 5 elements and 6 aspheric surfaces. The focal length is 5.624 mm, with a half field
of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7881 | 1.291 | 1.5891 / 61.24 | element 1, asphere |
| 2 | -6.6148 | 0.06 | air | asphere |
| 3 | -7.2035 | 0.4 | 1.6259 / 35.74 | element 2 |
| 4 | 2.7597 | 0.641 | 1.62 / 62.25 | element 3 |
| 5 | 4.7297 | 0.677 | air |  |
| 6 | -13.4886 | 1.437 | 1.53 / 55.75 | element 4, asphere |
| 7 | -1.1462 | 0.1 | air | asphere |
| 8 | -6.2295 | 0.759 | 1.53 / 55.75 | element 5, asphere |
| 9 | 1.4829 | 1 | air | asphere |
| 10 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.69312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.7374578 | 1.0700196E-02 | -6.5467973E-04 | 1.0509947E-03 | 0 | 0 | 0 |
| 2 | -7.2949803 | 5.4650406E-03 | -8.4620505E-04 | 7.5576762E-04 | 0 | 0 | 0 |
| 6 | -26.584131 | -8.6367117E-03 | -6.3076341E-03 | -1.3585636E-03 | 1.2382542E-03 | -1.6454044E-04 | 0 |
| 7 | -4.8592648 | -7.2215449E-02 | 2.6070742E-02 | -7.2658522E-03 | 7.894185E-04 | 8.1692928E-05 | 0 |
| 8 | -337.32185 | -5.2360664E-02 | -1.5133003E-03 | 6.9461443E-03 | -2.1219507E-03 | 2.8397875E-04 | -1.4416653E-05 |
| 9 | -6.9368384 | -3.8836165E-02 | 7.698616E-03 | -1.0164908E-03 | 6.4937792E-05 | -1.7657091E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.624 | mm | 0.0225 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
