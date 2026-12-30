# Camera lens, 4 elements, 1 mm

- lens: US7345830B2/example-4
- source: US7345830B2
- example: Example 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens". It has 4 elements and 8
aspheric surfaces. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01948 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3689 | 0.24012 | 1.472819 / 77.6 | 2 in the patent, element 1, asphere |
| 2 | 17.3941 | 0.15241 | air | 3 in the patent, asphere |
| 3 | -0.4706 | 0.12772 | 1.609211 / 27.2 | 4 in the patent, element 2, asphere |
| 4 | -1.2983 | 0.01948 | air | 5 in the patent, asphere |
| 5 | 0.7869 | 0.14115 | 1.512221 / 56.2 | 6 in the patent, element 3, asphere |
| 6 | 0.9131 | 0.03576 | air | 7 in the patent, asphere |
| 7 | 0.3385 | 0.16252 | 1.512221 / 56.2 | 8 in the patent, element 4, asphere |
| 8 | 0.2711 | 0.13636 | air | 9 in the patent, asphere |
| 9 | infinity | 0.05844 | 1.518249 / 64.1 | 10 in the patent |
| 10 | infinity | 0.08026 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.484 | -0.3093 | 0.8787 | -34.78 | -113 | 612.1 | 770.3 | 7262 | -100400 |
| 2 | 51.68 | -0.2114 | -1.004 | -13.13 | -37.05 | 49.79 | -377.7 | -8922 | 14730 |
| 3 | 1.829 | -0.8854 | -2.39 | 50.35 | -342.3 | -904.9 | 6825 | 41810 | -255300 |
| 4 | -3.406 | -3.168 | -9.61 | 77.15 | 19.71 | -405.7 | -505 | 1190 | -2118 |
| 5 | -49.93 | -2.926 | 8.618 | 4.731 | -28.25 | -129.8 | 104.2 | 1190 | -2118 |
| 6 | -12.82 | -0.2621 | -1.406 | -2.61 | 2.505 | -6.349 | 8.808 | 82.64 | -196.8 |
| 7 | -13.65 | 1.122 | -10.51 | -1.643 | 13.6 | 46.91 | -24.25 | -33.12 | -299.7 |
| 8 | -5.883 | 0.05713 | -6.687 | 13.47 | -12.18 | -14.88 | 33.26 | 27.24 | -56.23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.5 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The K of the patent is 1 + K of this file: K = 1 means a sphere there, and rays come together only
  this way.
