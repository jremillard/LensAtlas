# Miniature camera lens, 2 elements, 2.1 mm

- lens: US6650485B2/embodiment-4
- source: US6650485B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens". It has
2 elements and 4 aspheric surfaces. The focal length is 2.1 mm.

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
| 1 | infinity | 0.3944 | air | stop |
| 2 | 2.263 | 1.49 | 1.53105 / 55.5 | element 1, asphere |
| 3 | -0.6 | 0.2516 | air | asphere |
| 4 | -0.3228 | 0.6979 | 1.583641 / 30.2 | element 2, asphere |
| 5 | -0.6211 | 0 | air | asphere |
| 6 | infinity | 0.55 | 1.516798 / 64.2 |  |
| 7 | infinity | 0.8456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.70921 | 1.2952E-02 | -4.6046E-02 | 6.0066E-05 | 2.6023E-05 |
| 3 | -2.41564 | -1.4771E-01 | -2.0134E-03 | -1.6147E-05 | -1.0452E-07 |
| 4 | -1.57437 | 5.9928E-02 | 8.1765E-04 | 6.7898E-06 | 4.5253E-08 |
| 5 | -1.37642 | 1.5125E-01 | 4.3679E-03 | 4.982E-04 | 1.4133E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
