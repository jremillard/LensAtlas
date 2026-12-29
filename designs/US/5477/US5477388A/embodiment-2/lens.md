# Wide-angle lens, 12 elements, 100 mm, f/3.5

- lens: US5477388A/embodiment-2
- source: US5477388A
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon corporation from the patent "Inverse telescopic wide angle lens". It has
12 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of
55 degrees.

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
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1141.843 | 9.868 | 1.77279 / 49.45 | element 1 |
| 2 | 94.601 | 85.526 | air | conic |
| 3 | 590.915 | 85.449 | 1.61293 / 36.98 | element 2 |
| 4 | -210.851 | 71.236 | 1.713 / 53.93 | element 3 |
| 5 | -495.018 | 1.315 | air |  |
| 6 | 139.541 | 9.868 | 1.6516 / 58.5 | element 4 |
| 7 | 97.296 | 23.026 | air |  |
| 8 | 176.25 | 39.473 | 1.62004 / 36.27 | element 5 |
| 9 | -201.482 | 84.21 | 1.80411 / 46.55 | element 6 |
| 10 | 208.521 | 1.315 | air |  |
| 11 | 131.381 | 13.157 | 1.58144 / 40.76 | element 7 |
| 12 | -540.218 | 24.342 | air |  |
| 13 | 211.677 | 19.736 | 1.5168 / 64.1 | element 8 |
| 14 | -96.54 | 6.578 | 1.79631 / 40.9 | element 9 |
| 15 | 242.213 | 7.894 | air |  |
| 16 | -3841.914 | 4.605 | 1.79504 / 28.57 | element 10 |
| 17 | 159.372 | 34.21 | 1.5168 / 64.1 | element 11 |
| 18 | -110.558 | 1.315 | air |  |
| 19 | 1646.11 | 23.026 | 1.5168 / 64.1 | element 12 |
| 20 | -172.89 | 250.995 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the shape of surface 2 is told in the text.
- Stop: the text puts the diaphragm between the front and the rear lens group. The lens table does
  not mark the place.
