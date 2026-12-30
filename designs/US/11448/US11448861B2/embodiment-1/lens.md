# Zoom lens, 7 elements, 29.94 to 15.18 mm, f/4.39 to 3.12

- lens: US11448861B2/embodiment-1
- source: US11448861B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.94 to 15.18
- f_number: 4.39 to 3.12
- half_field_deg: 5.2 to 10.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Zoom lens group". It has 7 elements
and 2 aspheric surfaces. The focal length is 29.94 to 15.18 mm at f/4.39 to 3.12, with a half field
of 5.2 to 10.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 29.94 | 4.39 | 5.2 | 0.03 | 2.14 | 6.33 |
| 2 | 21.96 | 3.76 | 7.1 | 3.1 | 2.81 | 2.59 |
| 3 | 15.18 | 3.12 | 10.45 | 7.48 | 0.48 | 0.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5227 | 3.2648 | 1.91 / 31.4 | element 1 |
| 2 | 8.5572 | 0.8066 | air |  |
| 3 | -18.141 | 0.42 | 1.65 / 58.4 | element 2 |
| 4 | 14.4384 | d4 | air |  |
| 5 | 6.9142 | 1.0224 | 1.74 / 52.7 | element 3 |
| 6 | -29.1766 | 0.03 | air |  |
| 7 | 22.9486 | 0.55 | 1.67 / 20.4 | element 4, asphere |
| 8 | 7.0216 | d8 | air | asphere |
| 9 | 27.0482 | 0.6036 | 1.5 / 81.6 | element 5 |
| 10 | -57.3354 | 0 | air |  |
| 11 | -57.3354 | 1.3721 | 1.93 / 20.9 | element 6 |
| 12 | -41.9373 | d12 | air |  |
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
| f_1 | focal length | position 1 | 29.94 | mm | 0.12 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 21.96 | mm | 0.0878 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 15.18 | mm | 0.0607 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `f_1` (calculated 30.20), `f_2` (calculated 22.20), `f_3` (calculated 15.38).
  All three are off by about 1 %, so the table is probably rounded or printed for another
  wavelength. No misprint was found.
