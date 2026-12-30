# Video camera zoom lens, 11 elements, 4.28 to 49.36 mm, f/1.66 to 2.42

- lens: US6038081A/example-2
- source: US6038081A
- example: Example 2 in text.md
- type: video camera zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.28 to 49.36
- f_number: 1.66 to 2.42
- half_field_deg: 29.8 to 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of four groups for a video camera, 12 times, with 6 plastic lenses and 6 aspheric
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
| 1 | 4.28 | 1.66 | 29.8 | 0.5 | 19.64 | 4.8 | 6.21 | 2.009198 |
| 2 | 14.54 | not given | not given | 10.75 | 9.39 | 2.47 | 8.54 | 2.003599 |
| 3 | 49.36 | 2.42 | 2.6 | 16.82 | 3.32 | 6.77 | 4.24 | 1.958232 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.744 | 7.1 | 1.497 / 56 | element 1, asphere |
| 2 | -24.682 | 2 | 1.583 / 30 | element 2 |
| 3 | 67.371 | 0.2 | air | asphere |
| 4 | 20.579 | 4.5 | 1.6968 / 55.5 | element 3 |
| 5 | -107.073 | d5 | air |  |
| 6 | infinity | 0.55 | 1.72916 / 54.7 | element 4 |
| 7 | 4.571 | 2.75 | air |  |
| 8 | -8.232 | 1.54 | 1.497 / 56 | element 5, asphere |
| 9 | 7.771 | 2.47 | 1.583 / 30 | element 6 |
| 10 | -22.535 | d10 | air | asphere |
| 11 | 21.663 | 1.73 | 1.48749 / 70.2 | element 7 |
| 12 | -61.979 | d12 | air |  |
| 13 | 9.268 | 4 | 1.497 / 56 | element 8, asphere |
| 14 | -16.346 | 1.9 | 1.583 / 30 | element 9 |
| 15 | 9.435 | 0.46 | air | asphere |
| 16 | 11.563 | 4.2 | 1.48749 / 70.2 | element 10 |
| 17 | -11.563 | d17 | air |  |
| 18 | infinity | 4.3 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 5.7665 | -1.0611E-05 | 2.1119E-07 | -1.547E-09 | 4.6512E-12 | -1.9611E-15 |
| 3 | 26.097 | -1.5791E-06 | 2.945E-07 | -2.668E-09 | 9.004E-12 | -7.4934E-15 |
| 8 | -1.0424 | 7.1329E-04 | -5.5208E-05 | 2.1638E-06 | 0 | 0 |
| 10 | -0.024422 | 1.6612E-04 | -1.596E-05 | -9.4443E-07 | 7.0751E-08 | 0 |
| 13 | 0.026494 | 2.8529E-05 | -3.1901E-06 | -7.9123E-08 | 2.1768E-09 | 0 |
| 15 | 2.031 | 1.6343E-04 | -1.4039E-05 | 9.9192E-10 | -1.2895E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.28 | mm | 0.02 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 14.54 | mm | 0.02 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 49.36 | mm | 0.02 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The A6 of surface 1 is printed as -2.1119E-07 and taken as +2.1119E-07; as printed, the tele end
  is not sharp.
- The last A10 stands alone in the text without its column. It belongs to surface 15 and not to
  surface 8: only so is the picture sharp.
- The place of the stop is not printed. Surface 11, the front of the third group, is a usual place.
- 6 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
