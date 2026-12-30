# Endoscope objective, 2 elements, 0.586 mm

- lens: US12019232B2/embodiment-1
- source: US12019232B2
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.586
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Endoscope lens,
camera module and endoscope". It has 2 elements and 4 aspheric surfaces. The focal length is 0.586
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.009672 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.976923 | 0.496712 | 1.851 / 40.1 | element 1, asphere |
| 2 | -0.380989 | 0.019344 | air | asphere |
| 3 | 3.204712 | 0.299125 | 1.545 / 56 | element 2, asphere |
| 4 | 0.646387 | 0.15 | air | asphere |
| 5 | infinity | 0.21 | 1.517 / 64.21 |  |
| 6 | infinity | 0.098817 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 26.759809 | -4.360434E-01 | -4.835128E+02 | 1.220048E+04 | 3.278592E+05 | -1.054969E+07 |
| 2 | -3.351084 | -3.402961E+00 | -4.121543E+01 | 6.270839E+02 | -5.692451E+03 | 2.306126E+04 |
| 3 | 44.06224 | -1.409672E+00 | -5.634296E+01 | 1.27878E+02 | 1.645103E+03 | -5.311689E+03 |
| 4 | -0.550156 | -2.344056E+00 | -3.254907E+01 | 1.535844E+02 | -3.386175E+02 | 2.06071E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.586 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
