# Video camera zoom lens, 11 elements, 4.28 to 49.47 mm, f/1.66 to 2.39

- lens: US6038081A/example-10
- source: US6038081A
- example: Example 10 in text.md
- type: video camera zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.28 to 49.47
- f_number: 1.66 to 2.39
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
| 1 | 4.28 | 1.66 | 29.9 | 0.6 | 25.37 | 7.2 | 8.05 | 2.000271 |
| 2 | 14.56 | not given | not given | 14.77 | 11.2 | 3.38 | 11.87 | 2.006223 |
| 3 | 49.47 | 2.39 | 2.7 | 23.15 | 2.82 | 4.06 | 11.19 | 1.99888 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.398 | 6.9 | 1.5247 / 56 | element 1, asphere |
| 2 | -29.159 | 2 | 1.583 / 30 | element 2 |
| 3 | 1342.071 | 0.2 | air | asphere |
| 4 | 24.371 | 4.5 | 1.60311 / 60.7 | element 3 |
| 5 | -423.607 | d5 | air |  |
| 6 | 72.533 | 0.55 | 1.713 / 53.9 | element 4 |
| 7 | 5.337 | 3.35 | air |  |
| 8 | -8.268 | 1.65 | 1.497 / 56 | element 5, asphere |
| 9 | 8.603 | 2.7 | 1.583 / 30 | element 6 |
| 10 | -28.81 | d10 | air | asphere |
| 11 | 20.448 | 2.5 | 1.497 / 56 | element 7, asphere |
| 12 | -41.618 | d12 | air | asphere |
| 13 | 17.32 | 3.4 | 1.497 / 56 | element 8, asphere |
| 14 | -17.714 | 2.1 | 1.583 / 30 | element 9 |
| 15 | 9.942 | 0.3 | air | asphere |
| 16 | 10.897 | 4.1 | 1.58913 / 61.2 | element 10 |
| 17 | -16.975 | d17 | air |  |
| 18 | infinity | 4.48 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 21.446 | 3.9474E-06 | -1.5286E-08 | 2.0471E-10 | -7.5663E-13 | 1.1535E-15 |
| 3 | 31.485 | 9.6554E-06 | -1.1505E-08 | 2.2193E-10 | -6.8565E-13 | 7.6788E-16 |
| 8 | -0.83685 | 2.3197E-04 | 6.2076E-06 | -4.301E-06 | 3.863E-07 | -1.1971E-08 |
| 10 | -0.068456 | 6.5563E-05 | -4.4002E-06 | -1.4531E-07 | 5.5504E-09 | 0 |
| 11 | -0.10284 | -5.397E-04 | 5.055E-05 | -2.5447E-06 | 6.4902E-08 | -6.5785E-10 |
| 12 | -0.2437 | -5.609E-04 | 5.7383E-05 | -2.778E-06 | 6.8124E-08 | -6.6989E-10 |
| 13 | -0.054375 | -1.2796E-04 | 2.0024E-05 | -1.0117E-06 | 2.2356E-08 | -1.9562E-10 |
| 15 | -4.1732 | 5.8809E-04 | 8.5151E-06 | -9.8369E-07 | 3.2033E-08 | -3.8912E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.28 | mm | 0.02 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 14.56 | mm | 0.02 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 49.47 | mm | 0.02 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last A12 of the list stands alone in the text without its column. It belongs to surface 15 and
  not to surface 10: only so is the picture sharp.
- The place of the stop is not printed. Surface 11, the front of the third group, is a usual place.
- 7 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
