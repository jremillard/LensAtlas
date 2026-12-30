# Video camera zoom lens, 11 elements, 4.28 to 49.42 mm, f/1.66 to 2.53

- lens: US6038081A/example-8
- source: US6038081A
- example: Example 8 in text.md
- type: video camera zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.28 to 49.42
- f_number: 1.66 to 2.53
- half_field_deg: 29.9 to 2.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of four groups for a video camera, 12 times, with 7 plastic lenses and 8 aspheric
surfaces. The first lens, the biggest one, is plastic too, which makes the zoom light. By Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.28 | 1.66 | 29.9 | 0.6 | 23.87 | 7.41 | 8.04 | 1.998802 |
| 2 | 14.54 | not given | not given | 13.83 | 10.64 | 3.4 | 12.05 | 1.997315 |
| 3 | 49.42 | 2.53 | 2.7 | 21.65 | 2.82 | 4.18 | 11.27 | 1.996115 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.502 | 6.7 | 1.5122 / 57 | element 1, asphere |
| 2 | -26.689 | 2 | 1.583 / 30 | element 2 |
| 3 | -1873.298 | 0.2 | air | asphere |
| 4 | 23.46 | 4 | 1.58913 / 61.2 | element 3 |
| 5 | -498.501 | d5 | air |  |
| 6 | 79.651 | 0.55 | 1.7725 / 49.6 | element 4 |
| 7 | 5.259 | 3.05 | air |  |
| 8 | -8.246 | 1.65 | 1.497 / 56 | element 5, asphere |
| 9 | 8.513 | 2.6 | 1.583 / 30 | element 6 |
| 10 | -27.28 | d10 | air | asphere |
| 11 | 19.254 | 2.5 | 1.497 / 56 | element 7, asphere |
| 12 | -41.687 | d12 | air | asphere |
| 13 | 17.308 | 3.4 | 1.497 / 56 | element 8, asphere |
| 14 | -17.714 | 2.1 | 1.583 / 30 | element 9 |
| 15 | 9.933 | 0.3 | air | asphere |
| 16 | 10.888 | 4.1 | 1.58913 / 61.2 | element 10 |
| 17 | -16.96 | d17 | air |  |
| 18 | infinity | 4.48 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 21.054 | 2.4297E-07 | -2.2689E-08 | 3.1345E-10 | -1.4772E-12 | 2.7507E-15 |
| 3 | 31.491 | 8.269E-06 | -1.4565E-08 | 3.2743E-10 | -1.2735E-12 | 2.1002E-15 |
| 8 | -0.6045 | 2.3197E-04 | 6.631E-06 | -4.301E-06 | 3.8867E-07 | -1.239E-08 |
| 10 | -0.066306 | 2.6455E-05 | -4.1223E-06 | -1.5672E-07 | 5.3345E-09 | 0 |
| 11 | -0.10562 | -5.405E-04 | 5.0631E-05 | -2.5501E-06 | 6.4928E-08 | -6.5338E-10 |
| 12 | -0.24445 | -5.5591E-04 | 5.7184E-05 | -2.7751E-06 | 6.816E-08 | -6.6765E-10 |
| 13 | -0.058141 | -1.283E-04 | 1.9963E-05 | -1.0075E-06 | 2.245E-08 | -1.9907E-10 |
| 15 | -4.1675 | 5.9356E-04 | 8.5282E-06 | -9.7259E-07 | 3.1741E-08 | -3.8912E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.28 | mm | 0.02 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 14.54 | mm | 0.02 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 49.42 | mm | 0.02 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last A12 of the list stands alone in the text without its column. It belongs to surface 15 and
  not to surface 10: only so is the picture sharp.
- Two terms are printed under a wrong name in the text: the A10 of surface 13 as A8. Example 9 has
  the same terms with the right names.
- The place of the stop is not printed. Surface 11, the front of the third group, is a usual place.
- 7 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
