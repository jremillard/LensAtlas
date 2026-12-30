# Miniature camera lens, 6 elements, 1.22 mm

- lens: US12085693B2/example-6
- source: US12085693B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.22
- f_number: not given
- half_field_deg: 82.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical lens group". It
has 6 elements and 10 aspheric surfaces. The focal length is 1.22 mm, with a half field of 82.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 82.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.9265 | 0.9691 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.2854 | 1.4074 | air | asphere |
| 3 | -2.2734 | 0.4484 | 1.55 / 56.1 | element 2, asphere |
| 4 | 1.6025 | 0.1465 | air | asphere |
| 5 | 1.434 | 1.1076 | 1.75 / 35 | element 3 |
| 6 | -6.2814 | 0.047 | air |  |
| 7 | infinity | 0.0388 | air | stop in the patent, stop |
| 8 | 2.2281 | 0.5515 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -1.166 | 0.0721 | air | 8 in the patent, asphere |
| 10 | -1.5344 | 0.244 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 9.4652 | 0.3464 | air | 10 in the patent, asphere |
| 12 | 1.8362 | 0.5314 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 11.6924 | 1.484 | air | 12 in the patent, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.8813 | -5.118E-04 | 1.9127E-05 | 0 | 0 | 0 | 0 |
| 2 | -0.1774 | 0.0012235 | -0.0098278 | 0 | 0 | 0 | 0 |
| 3 | -11.249 | 0.0045198 | 2.7472E-05 | 0 | 0 | 0 | 0 |
| 4 | 1.7793 | 0.17496 | -0.039243 | 0 | 0 | 0 | 0 |
| 8 | -0.423 | 8.7315E-04 | -1.0572 | 5.9127 | -16.905 | 14.503 | 0 |
| 9 | -0.0091 | 0.39381 | -1.6635 | 4.1152 | -6.6907 | 2.2468 | 0 |
| 10 | -1.9649 | 0.42454 | -1.3171 | 2.0226 | -2.5066 | 0 | 0 |
| 11 | -91.8192 | 0.1195 | -0.037646 | -0.091249 | -0.051741 | 4.9806E-29 | 0 |
| 12 | -21.8519 | 0.17216 | -0.37902 | 0.49725 | -0.41001 | 0.18106 | -0.03348 |
| 13 | 8.1008 | -0.030309 | 0.12582 | -0.24607 | 0.26178 | -0.14476 | 0.033125 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.22 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| f_element1 | focal length of element 1 in air |  | -2.96 | mm | 0.0237 | printed | lens table of Example 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.65 | mm | 0.0132 | printed | lens table of Example 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.65 | mm | 0.0132 | printed | lens table of Example 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.49 | mm | 0.0119 | printed | lens table of Example 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.96 | mm | 0.0157 | printed | lens table of Example 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 3.91 | mm | 0.0313 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.2099),
  `f_element4` (calculated 1.47685). The patent means something else, or the number was misread.
