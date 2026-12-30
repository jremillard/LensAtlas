# Zoom lens, 7 elements, 29.94 mm, f/4.39

- lens: US11448861B2/embodiment-1
- source: US11448861B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.94
- f_number: 4.39
- half_field_deg: 5.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Zoom lens group". It has 7 elements
and 2 aspheric surfaces. The focal length is 29.94 mm at f/4.39, with a half field of 5.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5227 | 3.2648 | 1.91 / 31.4 | element 1 |
| 2 | 8.5572 | 0.8066 | air |  |
| 3 | -18.141 | 0.42 | 1.65 / 58.4 | element 2 |
| 4 | 14.4384 | 0.03 | air |  |
| 5 | 6.9142 | 1.0224 | 1.74 / 52.7 | element 3 |
| 6 | -29.1766 | 0.03 | air |  |
| 7 | 22.9486 | 0.55 | 1.67 / 20.4 | element 4, asphere |
| 8 | 7.0216 | 2.14 | air | asphere |
| 9 | 27.0482 | 0.6036 | 1.5 / 81.6 | element 5 |
| 10 | -57.3354 | 0 | air |  |
| 11 | -57.3354 | 1.3721 | 1.93 / 20.9 | element 6 |
| 12 | -41.9373 | 6.33 | air |  |
| 13 | -6.1084 | 1.2323 | 1.93 / 20.9 | element 7 |
| 14 | -6.6345 | 14.5 | air |  |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 5.5482E-04 | -6.7063E-05 | 1.9924E-06 | -2.8679E-08 | 2.1129E-10 |
| 8 | 0 | 1.4492E-03 | -5.2293E-05 | 3.6304E-06 | -1.0936E-07 | 1.7587E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.94 | mm | 0.12 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 30.1999). The
  patent means something else, or the number was misread.
- The space after surface 4, 8, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
