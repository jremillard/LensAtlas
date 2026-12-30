# Zoom lens, 7 elements, 35.33 to 12.89 mm, f/4.19 to 2.45

- lens: US11448861B2/embodiment-3
- source: US11448861B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.33 to 12.89
- f_number: 4.19 to 2.45
- half_field_deg: 4.45 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Zoom lens group". It has 7 elements
and 2 aspheric surfaces. The focal length is 35.33 to 12.89 mm at f/4.19 to 2.45, with a half field
of 4.45 to 12.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 35.33 | 4.19 | 4.45 | 0.03 | 0.02 | 17.55 |
| 2 | 20 | 3.01 | 7.9 | 5.74 | 0.07 | 8.48 |
| 3 | 12.89 | 2.45 | 12.5 | 13.11 | 0 | 4.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2831 | 3.3927 | 1.91 / 31.4 | element 1 |
| 2 | 8.7411 | 1.0372 | air |  |
| 3 | -180.7267 | 0.25 | 1.65 / 58.4 | element 2 |
| 4 | 8.6366 | d4 | air |  |
| 5 | 8.532 | 1.016 | 1.74 / 52.7 | element 3 |
| 6 | -66.0563 | 0.03 | air |  |
| 7 | 22.6594 | 0.5 | 1.67 / 20.4 | element 4, asphere |
| 8 | 24.3013 | d8 | air | asphere |
| 9 | 8.1849 | 0.7322 | 1.5 / 81.6 | element 5 |
| 10 | 33.6591 | 0 | air |  |
| 11 | 33.6591 | 1.1795 | 1.93 / 20.9 | element 6 |
| 12 | 7.861 | d12 | air |  |
| 13 | 7.3827 | 1.2294 | 1.93 / 20.9 | element 7 |
| 14 | 8.1383 | 7.5282 | air |  |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 4.9893E-05 | -4.5445E-05 | 3.8446E-05 | -1.193E-05 | 2.2894E-06 | -2.7422E-07 | 1.995E-08 |
| 8 | 0 | 4.0672E-04 | -4.6538E-05 | 4.5668E-05 | -1.4694E-05 | 2.926E-06 | -3.6195E-07 | 2.7067E-08 |

| surface | A18 | A20 |
|---|---|---|
| 7 | -8.0674E-10 | 1.3912E-11 |
| 8 | -1.1185E-09 | 1.9572E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.33 | mm | 0.141 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 12.89 | mm | 0.0516 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 35.1405), `f_3`
  (calculated 12.9652). The patent means something else, or the number was misread.
