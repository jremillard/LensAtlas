# Zoom lens, 10 elements, 9.99 mm

- lens: US5969879A/embodiment-2
- source: US5969879A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.99
- f_number: not given
- half_field_deg: 10.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
10 elements and one aspheric surface. The focal length is 9.99 mm, with a half field of 10.49
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 10.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.244 | 1 | 1.847 / 23.8 | element 1 |
| 2 | 28.436 | 5.03 | 1.774 / 49.6 | element 2 |
| 3 | 409.333 | 0.1 | air |  |
| 4 | 22.304 | 3.48 | 1.639 / 55.5 | element 3 |
| 5 | 52.809 | 4.056 | air |  |
| 6 | 57.073 | 0.8 | 1.806 / 33.3 | element 4 |
| 7 | 6.846 | 4.04 | air |  |
| 8 | -29.875 | 0.8 | 1.518 / 59 | element 5 |
| 9 | 8.127 | 2 | 1.847 / 23.8 | element 6 |
| 10 | 35.711 | 15.578 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 20.212 | 2.2 | 1.774 / 49.6 | element 7 |
| 13 | -12.433 | 0.3 | air |  |
| 14 | -10.753 | 0.8 | 1.728 / 28.3 | element 8 |
| 15 | -53.237 | 8.082 | air |  |
| 16 | 19.408 | 0.8 | 1.847 / 23.8 | element 9 |
| 17 | 10.033 | 2.12 | 1.589 / 61.3 | element 10 |
| 18 | -24.725 | 5.644 | air | asphere |
| 19 | infinity | 5 | 1.517 / 64.2 |  |
| 20 | infinity | 5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -7.514932 | 2.71327E-05 | -1.22756E-06 | 6.80569E-08 | -1.19203E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.99 | mm | 0.04 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 15, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
