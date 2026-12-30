# Miniature camera lens, 5 elements, 2.21 mm

- lens: US12078784B2/example-4
- source: US12078784B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.21
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.184 | 0.3289 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.2863 | 0.8611 | air | asphere |
| 3 | infinity | 0.0794 | air | stop in the patent, stop |
| 4 | 4.2238 | 0.6103 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -2.298 | 0.2601 | air | 4 in the patent, asphere |
| 6 | 197.5863 | 0.2684 | 1.67 / 20.3 | 5 in the patent, element 3, asphere |
| 7 | -99 | 0.3064 | air | 6 in the patent, asphere |
| 8 | -2.3501 | 0.9086 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -0.9209 | 0.028 | air | 8 in the patent, asphere |
| 10 | 1.6228 | 0.5293 | 1.67 / 20.3 | 9 in the patent, element 5, asphere |
| 11 | 0.7388 | 0.7112 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3594 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -52.9162 | 0.26002 | -0.26004 | 0.34196 | -0.40057 | 0.37133 | -0.24584 | 0.10653 |
| 2 | -36.9066 | 0.37089 | -0.33734 | 0.8225 | -1.9374 | 3.8619 | -5.1504 | 4.2215 |
| 4 | -60.4636 | 0.041879 | -0.34083 | 2.498 | -29.064 | 196.33 | -796.94 | 1895.8 |
| 5 | 2.287 | -0.16602 | -0.16797 | 0.91586 | -2.7011 | -1.0961 | 26.277 | -70.188 |
| 6 | -99 | -0.25978 | -0.186 | -0.064436 | 3.4619 | -14.607 | 32.167 | -39.495 |
| 7 | -99 | -0.039646 | -0.5627 | 1.9217 | -3.9966 | 5.5619 | -4.8456 | 2.3939 |
| 8 | -7.6897 | 0.19233 | -0.68453 | 1.6705 | -2.5444 | 2.5269 | -1.6376 | 0.66191 |
| 9 | -0.9708 | 0.18141 | -0.32465 | 0.55882 | -0.68116 | 0.59805 | -0.35764 | 0.13311 |
| 10 | -2.9867 | -0.29123 | 0.046572 | 0.16437 | -0.25686 | 0.18973 | -0.082879 | 0.020687 |
| 11 | -3.2862 | -0.19733 | 0.1651 | -0.10732 | 0.050308 | -0.016711 | 0.0038166 | -5.6857E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -0.026821 | 0.0029386 |
| 2 | -1.8539 | 0.31601 |
| 4 | -2452.4 | 1319.6 |
| 5 | 80.142 | -35.522 |
| 6 | 25.027 | -6.2936 |
| 7 | -0.5628 | 0.037549 |
| 8 | -0.14961 | 0.014196 |
| 9 | -0.02642 | 0.0019649 |
| 10 | -0.0022236 | -7.0476E-06 |
| 11 | 4.9697E-05 | -1.9326E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.21 | mm | 0.00884 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.18885). The
  patent means something else, or the number was misread.
