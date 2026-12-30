# Video camera zoom lens, 11 elements, 4.59 to 52.92 mm, f/1.66 to 2.76

- lens: US6038081A/example-6
- source: US6038081A
- example: Example 6 in text.md
- type: video camera zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 52.92
- f_number: 1.66 to 2.76
- half_field_deg: 28 to 2.5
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
| 1 | 4.59 | 1.66 | 28 | 0.55 | 20.32 | 7.75 | 7.9 | 2.011475 |
| 2 | 15.96 | not given | not given | 12.24 | 8.63 | 3.38 | 12.27 | 2.014694 |
| 3 | 52.92 | 2.76 | 2.5 | 19.15 | 1.72 | 5.37 | 10.28 | 1.972776 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.6 | 5.5 | 1.5247 / 56 | element 1, asphere |
| 2 | -30.702 | 1.5 | 1.583 / 30 | element 2 |
| 3 | 79.293 | 0.2 | air | asphere |
| 4 | 20.392 | 3.5 | 1.62299 / 58.2 | element 3 |
| 5 | -415.082 | d5 | air |  |
| 6 | 63.888 | 0.55 | 1.7725 / 49.6 | element 4 |
| 7 | 5.319 | 2.7 | air |  |
| 8 | -6.987 | 1 | 1.497 / 56 | element 5, asphere |
| 9 | 5.819 | 2.3 | 1.583 / 30 | element 6 |
| 10 | -35.331 | d10 | air | asphere |
| 11 | 16.321 | 2.55 | 1.497 / 56 | element 7, asphere |
| 12 | -39.845 | d12 | air | asphere |
| 13 | 16.859 | 3.2 | 1.497 / 56 | element 8, asphere |
| 14 | -16.636 | 1.5 | 1.583 / 30 | element 9 |
| 15 | 9.744 | 0.35 | air | asphere |
| 16 | 12.82 | 4.1 | 1.58913 / 61.2 | element 10 |
| 17 | -12.82 | d17 | air |  |
| 18 | infinity | 4.48 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | 7.8277 | 0 | 4.1795E-06 | 2.3209E-08 | -8.2195E-11 | 3.5161E-13 | -1.3571E-15 |
| 3 | 31.439 | 0 | 1.4202E-05 | 5.9546E-09 | 4.5214E-10 | -3.8174E-12 | 8.4767E-15 |
| 8 | -0.97928 | 0 | 6.747E-05 | -1.5708E-06 | -4.2952E-06 | 3.8301E-07 | -1.0772E-08 |
| 10 | -0.029256 | 0 | 1.2519E-04 | -2.9648E-06 | -2.0145E-07 | 1.6648E-08 | 0 |
| 11 | 0.20908 | 0 | -5.6916E-04 | 5.3113E-05 | -2.6243E-06 | 6.5278E-08 | -6.5365E-10 |
| 12 | -0.24576 | 6.4379E-06 | -5.4909E-04 | 5.6164E-05 | -2.6339E-06 | 6.2752E-08 | -6.1098E-10 |
| 13 | 0.4484 | 0 | -3.1678E-04 | 2.2999E-05 | -1.3247E-06 | 3.2238E-08 | -3.1576E-10 |
| 15 | -4.0693 | 0 | 4.61E-04 | 1.1966E-05 | -1.3673E-06 | 4.5413E-08 | -5.604E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.02 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 15.96 | mm | 0.02 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 52.92 | mm | 0.02 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last A12 of the list stands alone in the text without its column. It belongs to surface 15 and
  not to surface 10: only so is the picture sharp.
- The place of the stop is not printed. Surface 11, the front of the third group, is a usual place.
- 7 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
