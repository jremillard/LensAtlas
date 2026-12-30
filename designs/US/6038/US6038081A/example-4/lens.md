# Video camera zoom lens, 11 elements, 4.59 to 44.1 mm, f/1.66 to 2.92

- lens: US6038081A/example-4
- source: US6038081A
- example: Example 4 in text.md
- type: video camera zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 44.1
- f_number: 1.66 to 2.92
- half_field_deg: 28.1 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of four groups for a video camera, 10 times, with 8 plastic lenses and 8 aspheric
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
| 1 | 4.59 | 1.66 | 28.1 | 0.55 | 18.92 | 8.32 | 7.65 | 2.004566 |
| 2 | 14.67 | not given | not given | 11.36 | 8.11 | 3.83 | 12.14 | 2.001738 |
| 3 | 44.1 | 2.92 | 3 | 17.75 | 1.72 | 3.62 | 12.35 | 1.95466 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.985 | 5.5 | 1.5247 / 56 | element 1, asphere |
| 2 | -18.152 | 1.5 | 1.583 / 30 | element 2 |
| 3 | -130.078 | 0.2 | air | asphere |
| 4 | 21.285 | 3.7 | 1.5247 / 56 | element 3 |
| 5 | -138.844 | d5 | air |  |
| 6 | 59.909 | 0.55 | 1.7725 / 49.6 | element 4 |
| 7 | 4.992 | 2.6 | air |  |
| 8 | -6.829 | 1 | 1.497 / 56 | element 5, asphere |
| 9 | 6.442 | 2.2 | 1.583 / 30 | element 6 |
| 10 | -27.611 | d10 | air | asphere |
| 11 | 15.495 | 2.55 | 1.497 / 56 | element 7, asphere |
| 12 | -36.512 | d12 | air | asphere |
| 13 | 17.312 | 3.2 | 1.497 / 56 | element 8, asphere |
| 14 | -13.39 | 1.5 | 1.583 / 30 | element 9 |
| 15 | 9.756 | 0.35 | air | asphere |
| 16 | 12.575 | 4.1 | 1.58913 / 61.2 | element 10 |
| 17 | -12.575 | d17 | air |  |
| 18 | infinity | 4.48 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | 7.3669 | 0 | -1.25644E-06 | -5.93197E-09 | 1.37858E-10 | 6.36718E-13 | -1.88541E-15 |
| 3 | 31.3193 | 0 | 7.69046E-06 | -1.45473E-08 | 1.57536E-10 | 2.29179E-12 | -1.14979E-14 |
| 8 | -1.0412 | 0 | 1.4529E-04 | -1.1071E-05 | -3.9745E-06 | 3.9316E-07 | -1.0772E-08 |
| 10 | 0.23496 | 0 | 7.6273E-05 | -4.463E-06 | -3.1829E-07 | 1.7436E-08 | 0 |
| 11 | 0.40194 | 0 | -5.6266E-04 | 5.1625E-05 | -2.5758E-06 | 6.4442E-08 | -6.4453E-10 |
| 12 | -0.27021 | 6.4379E-06 | -5.1903E-04 | 5.4096E-05 | -2.582E-06 | 6.2429E-08 | -6.1098E-10 |
| 13 | 0.73705 | 0 | -3.3959E-04 | 2.6882E-05 | -1.6371E-06 | 4.2405E-08 | -4.3437E-10 |
| 15 | -4.5593 | 0 | 5.1864E-04 | 1.4735E-05 | -1.7476E-06 | 6.1647E-08 | -8.0236E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.02 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 14.67 | mm | 0.02 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 44.1 | mm | 0.02 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last A12 of the list stands alone in the text without its column. It belongs to surface 15 and
  not to surface 10: only so is the picture sharp.
- The space d17 at the tele end is printed as 13.35 and taken as 12.35: d12 and d17 add up to 15.97
  at the other two positions, and only so does the image stay in place.
- The place of the stop is not printed. Surface 11, the front of the third group, is a usual place.
- 8 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
