# Miniature camera lens, 2 elements, 1.93 mm

- lens: US6650485B2/embodiment-5
- source: US6650485B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.93
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens". It has
2 elements and 4 aspheric surfaces. The focal length is 1.93 mm.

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
| 1 | infinity | 0.3446 | air | stop |
| 2 | 2.086 | 1.4277 | 1.531029 / 55.5 | element 1, asphere |
| 3 | -0.6 | 0.3565 | air | asphere |
| 4 | -0.3489 | 0.7996 | 1.583599 / 30.5 | element 2, asphere |
| 5 | -0.6158 | 0 | air | asphere |
| 6 | infinity | 0.55 | 1.51678 / 64.2 |  |
| 7 | infinity | 0.2803 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -27.9387 | 2.5715E-02 | -9.3289E-02 | 1.6142E-04 | 9.2758E-05 |
| 3 | -1.9142 | -2.4149E-01 | -4.0915E-03 | -4.3428E-05 | -3.7265E-07 |
| 4 | -1.6239 | 9.8149E-02 | 1.6608E-03 | 1.8262E-05 | 1.6129E-07 |
| 5 | -1.5803 | 2.149E-01 | 8.8441E-03 | 1.3388E-03 | 5.0377E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.93 | mm | 0.00772 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
