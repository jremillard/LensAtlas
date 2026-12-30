# Video camera zoom lens, 11 elements, 4.28 to 49.46 mm, f/1.66 to 2.53

- lens: US6038081A/example-9
- source: US6038081A
- example: Example 9 in text.md
- type: video camera zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.28 to 49.46
- f_number: 1.66 to 2.53
- half_field_deg: 29.6 to 2.7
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
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.28 | 1.66 | 29.6 | 0.6 | 23.87 | 7.41 | 8.04 | 1.99869 |
| 2 | 14.55 | not given | not given | 13.83 | 10.64 | 3.4 | 12.04 | 2.006023 |
| 3 | 49.46 | 2.53 | 2.7 | 21.65 | 2.82 | 4.19 | 11.25 | 2.00119 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.524 | 2 | 1.583 / 30 | element 1, asphere |
| 2 | 17.052 | 0.3 | air |  |
| 3 | 17.723 | 6.5 | 1.497 / 56 | element 2 |
| 4 | 173.283 | 0.2 | air | asphere |
| 5 | 21.766 | 4.2 | 1.60311 / 60.7 | element 3 |
| 6 | -2009.441 | d6 | air |  |
| 7 | 79.651 | 0.55 | 1.7725 / 49.6 | element 4 |
| 8 | 5.259 | 3.05 | air |  |
| 9 | -8.246 | 1.65 | 1.497 / 56 | element 5, asphere |
| 10 | 8.513 | 2.6 | 1.583 / 30 | element 6 |
| 11 | -27.28 | d11 | air | asphere |
| 12 | 19.254 | 2.5 | 1.497 / 56 | element 7, asphere |
| 13 | -41.687 | d13 | air | asphere |
| 14 | 17.308 | 3.4 | 1.497 / 56 | element 8, asphere |
| 15 | -17.714 | 2.1 | 1.583 / 30 | element 9 |
| 16 | 9.933 | 0.3 | air | asphere |
| 17 | 10.888 | 4.1 | 1.58913 / 61.2 | element 10 |
| 18 | -16.96 | d18 | air |  |
| 19 | infinity | 4.48 | 1.51633 / 64.1 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 9.2047 | -2.9806E-06 | -4.1682E-08 | 2.7055E-10 | -9.4589E-13 | 7.4281E-17 |
| 4 | 31.298 | 5.9649E-06 | -4.9693E-08 | 4.4066E-10 | -1.2991E-12 | -2.1482E-15 |
| 9 | -0.6045 | 2.3197E-04 | 6.631E-06 | -4.301E-06 | 3.8867E-07 | -1.2387E-08 |
| 11 | -0.066306 | 2.6455E-05 | -4.1223E-06 | -1.5672E-07 | 5.3345E-09 | 0 |
| 12 | -0.10562 | -5.405E-04 | 5.0631E-05 | -2.5501E-06 | 6.4928E-08 | -6.5338E-10 |
| 13 | -0.24445 | -5.5591E-04 | 5.7184E-05 | -2.7751E-06 | 6.816E-08 | -6.6765E-10 |
| 14 | -0.058141 | -1.283E-04 | 1.9963E-05 | -1.0075E-06 | 2.245E-08 | -1.9907E-10 |
| 16 | -4.1675 | 5.9356E-04 | 8.5282E-06 | -9.7259E-07 | 3.1741E-08 | -3.8912E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.28 | mm | 0.02 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 14.55 | mm | 0.02 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 49.46 | mm | 0.02 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last A12 of the list stands alone in the text without its column. It belongs to surface 16 and
  not to surface 11: only so is the picture sharp.
- The last asphere is printed for surface 15. It is surface 16, the face that is surface 15 in
  examples 7 and 8; there is one more surface in front.
- The exponents of A6 and A8 on surface 9 are garbled in the text (6.6310^0 x 10^-6) and read as
  6.631E-06 and -4.301E-06.
- The place of the stop is not printed. Surface 12, the front of the third group, is a usual place.
- 7 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
