# Zoom lens, 9 elements, 24.7 to 48.5 mm, f/4.1

- lens: US5329402A/embodiment-2
- source: US5329402A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 4.1
- half_field_deg: 42.25 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 9 elements and one
aspheric surface. The focal length is 24.7 to 48.5 mm at f/4.1, with a half field of 42.25 to 24
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d16 | d17 |
|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.1 | 42.25 | 22.0776 | -0.0952 | 40.1791 |
| 2 | 35 | 4.1 | not given | 9.496 | 5.1324 | 44.9393 |
| 3 | 48.5 | 4.1 | 24 | 1.0978 | 9.1324 | 54.0301 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.532 | 1.6 | 1.67025 / 57.5 | element 1 |
| 2 | 16.144 | 0.03 | 1.49712 / 55.9 | element 2 |
| 3 | 16.116 | 7.5 | air | asphere |
| 4 | 64.557 | 1.8 | 1.64 / 60 | element 3 |
| 5 | 36.204 | 4.4 | air |  |
| 6 | 24.794 | 2.65 | 1.80458 / 25.5 | element 4 |
| 7 | 36.34 | d7 | air |  |
| 8 | 31.301 | 3.5 | 1.58144 / 40.8 | element 5 |
| 9 | -124.152 | 3.4 | air |  |
| 10 | 22.569 | 4 | 1.72 / 50.2 | element 6 |
| 11 | -377.632 | 0.75 | air |  |
| 12 | -50.19 | 6 | 1.86074 / 23 | element 7 |
| 13 | 20.303 | 1.1 | air |  |
| 14 | 52.134 | 1 | 1.84042 / 43.3 | element 8 |
| 15 | 19.29 | 5.35 | 1.60342 / 38 | element 9 |
| 16 | -22.094 | d16 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | -0.2 | 5.4982E-03 | 2.2741E-06 | -2.013E-08 | 1.1281E-10 | -7.0654E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 17 is the fixed diameter stop behind the second lens group, which only takes away marginal
  rays. The aperture stop is drawn, but its place is not told.
