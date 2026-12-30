# Zoom lens, 11 elements, 5.09 to 69.01 mm, f/3.4 to 6.21

- lens: US8488251B2/example-1
- source: US8488251B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.09 to 69.01
- f_number: 3.4 to 6.21
- half_field_deg: 35.02 to 3.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 11 elements and 2 aspheric surfaces. The focal length is 5.09 to
69.01 mm at f/3.4 to 6.21, with a half field of 35.02 to 3.25 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.4 | 35.02 | 0.85 | 20.7 | 5.17 | 4.64 |
| 2 | 7.36 | 3.71 | 27.85 | 3.93 | 14.18 | 4.83 | 7.02 |
| 3 | 42.51 | 5.01 | 5.5 | 24.38 | 2.02 | 8.62 | 12.62 |
| 4 | 69.01 | 6.21 | 3.25 | 27.26 | 2 | 22.57 | 3.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.91 | 1.1 | 1.80518 / 25.4 | element 1 |
| 2 | 26.922 | 3.02 | 1.497 / 81.5 | element 2 |
| 3 | 213.269 | 0.2 | air |  |
| 4 | 29.723 | 2.42 | 1.6968 / 55.5 | element 3 |
| 5 | 142.326 | d5 | air |  |
| 6 | 597.524 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 6.989 | 2.95 | air |  |
| 8 | -19.693 | 0.65 | 1.713 / 53.9 | element 5 |
| 9 | 27.817 | 1.1 | air |  |
| 10 | 17.283 | 1.26 | 1.94595 / 18 | element 6 |
| 11 | 100.561 | d11 | air |  |
| 12 | infinity | 1.97 | air |  |
| 13 | 5.868 | 2.6 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -22.271 | 1.98 | air | asphere |
| 15 | 112.968 | 0.7 | 1.90366 / 31.3 | element 8 |
| 16 | 4.627 | 0.23 | air |  |
| 17 | 5.315 | 2.2 | 1.58144 / 40.8 | element 9 |
| 18 | -599.875 | 0.6 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 19.791 | 2.12 | 1.804 / 46.6 | element 10 |
| 21 | -29.812 | 0.7 | 1.84666 / 23.9 | element 11 |
| 22 | 113.196 | d22 | air |  |
| 23 | infinity | 0.8 | 1.49831 / 65.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.0294966 | -2.56243E-04 | -3.86058E-06 | 5.95265E-07 | -2.52991E-08 |
| 14 | -21.4324 | 1.47358E-04 | 1.04081E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.18 | mm | 0.0247 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.0294 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.56 | mm | 0.0342 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 42.51 | mm | 0.17 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.15 | mm | 0.0566 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 69.01 | mm | 0.276 | printed | lens table of Example 1 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.56 | mm | 0.0345 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
