# Miniature camera lens, 2 elements, 3.5 mm

- lens: US6650485B2/embodiment-1
- source: US6650485B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens". It has
2 elements and 4 aspheric surfaces. The focal length is 3.5 mm.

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
| 1 | infinity | 0.1 | air | stop |
| 2 | 4.5248 | 2.46558 | 1.53105 / 55.5 | element 1, asphere |
| 3 | -1.4766 | 1.03908 | air | asphere |
| 4 | -0.5828 | 1.10729 | 1.53105 / 55.5 | element 2, asphere |
| 5 | -0.8074 | 0 | air | asphere |
| 6 | infinity | 0.3 | 1.51633 / 64.2 |  |
| 7 | infinity | 1.03326 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -28.34 | 4.7168E-03 | -5.541E-03 | 3.0989E-06 | 5.7558E-07 |
| 3 | -2.4276 | -4.4337E-02 | -2.4288E-04 | -8.3349E-07 | -2.3121E-09 |
| 4 | -1.4247 | 1.8005E-02 | 9.8555E-05 | 3.5042E-07 | 1.0007E-09 |
| 5 | -1.6372 | 3.9521E-02 | 5.2552E-04 | 2.5703E-05 | 3.126E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
