# Zoom lens, 10 elements, 1.15 to 1.86 mm, f/1.86

- lens: US10120171B2/embodiment-4
- source: US10120171B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.15 to 1.86
- f_number: 1.86
- half_field_deg: 87.8 to 86.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 6 aspheric surfaces. The focal length is 1.15 to 1.86 mm at
f/1.86, with a half field of 87.8 to 86.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 1.15 | 1.86 | 87.8 | 9.87 | 1.45 |
| 2 | 1.5 | 1.86 | 87.5 | 4.62 | 2.13 |
| 3 | 1.86 | 1.86 | 86.2 | 1.38 | 2.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.218 | 1.6 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 11.925 | 3.07 | air | asphere |
| 3 | 23.944 | 2.1 | 1.713 / 53.9 | element 2 |
| 4 | 4.108 | 3.82 | air |  |
| 5 | -9.872 | 3.67 | 1.9591 / 17.5 | element 3 |
| 6 | -8.616 | 0.24 | air |  |
| 7 | -7.977 | 2 | 1.757 / 47.8 | element 4 |
| 8 | -31.722 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | -9.823 | 2.19 | 1.5533 / 71.7 | element 5, asphere |
| 11 | -6.287 | 0.85 | air | asphere |
| 12 | 8.955 | 3.65 | 1.804 / 46.6 | element 6 |
| 13 | 12.723 | 1.56 | air |  |
| 14 | 17.092 | 1.8 | 1.9229 / 18.9 | element 7 |
| 15 | 5.755 | 1.71 | 1.5952 / 67.7 | element 8 |
| 16 | -22.728 | 0.1 | air |  |
| 17 | 6.69 | 2.78 | 1.497 / 81.5 | element 9 |
| 18 | -11.749 | 0.15 | air |  |
| 19 | 20.188 | 1 | 1.5533 / 71.7 | element 10, asphere |
| 20 | 99.863 | d20 | air | asphere |
| 21 | infinity | 1.4 | 1.5163 / 64.1 |  |
| 22 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.91599E-05 | 1.95889E-08 | 2.35765E-13 | -2.2989E-24 |
| 2 | 0 | -4.9507E-05 | -1.03858E-07 | 2.04512E-19 | 0 |
| 10 | 0 | -5.03695E-04 | -1.93973E-05 | 9.23087E-06 | 0 |
| 11 | 0 | 1.13149E-04 | 4.22661E-05 | -1.83881E-06 | 0 |
| 19 | 0 | 7.14424E-04 | 5.93826E-05 | -2.20228E-06 | 0 |
| 20 | 0 | 2.23907E-03 | 1.17517E-04 | 3.38135E-07 | 5.34043E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.15 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 87.8 deg, position 1 | 1.9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 1.5 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 1.86 | mm | 0.00744 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
