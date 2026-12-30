# Eyepiece, 4 elements, 19.9 mm

- lens: US10302906B2/embodiment-3
- source: US10302906B2
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.9
- f_number: not given
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Shenzhen NED Optics Co., Ltd. from the patent "Eyepiece optical system for near-eye
display, and head-mounted display device". It has 4 elements and 5 aspheric surfaces. The focal
length is 19.9 mm, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.24 | 2.8 | 1.69 / 53.2 | element 1, asphere |
| 2 | infinity | 0.1 | air |  |
| 3 | infinity | 16 | 1.81 / 25.5 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 12.16 | 1.8 | 1.63 / 23.3 | element 2, asphere |
| 6 | 4.81 | 1 | air | asphere |
| 7 | 7.98 | 6.1 | 1.74 / 49.3 | element 3, asphere |
| 8 | -17.54 | 1.4 | air | asphere |
| 9 | -44.39 | 1.5 | 1.69 / 31.2 | element 4 |
| 10 | 18.16 | 4.7 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 1.89 |
| 5 | 1.13 |
| 6 | -0.67 |
| 7 | -3.51 |
| 8 | -4.71 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.9 | mm | 0.0796 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 20.0751). The
  patent means something else, or the number was misread.
- The patent describes these surfaces as aspheres with the terms K, α2, α4, α6, but prints only K
  ("aspheric coefficient"). With K alone real rays far from the axis do not meet in one point, so
  the higher terms are missing in the patent.
