# Zoom eyepiece, 5 elements, 9.3 to 21 mm, example 2

- lens: US5734509A/example-2
- source: US5734509A
- example: Example 2, tables 2 and 5 in text.md
- type: zoom eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.3 to 21
- half_field_deg: 25 to 19.5
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece with a variable focal length for telescopes and binoculars by Nikon, from the patent
"Zoom lens system". The eye stays in its place while two groups move in opposite directions. The
picture of the objective lies between them. The single lens in the middle has one aspheric face
against the distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d3 | d5 | d8 |
|---|---|---|---|---|---|
| 1 | 9.3 | 25 | 3 | 42.7 | -17.9 |
| 2 | 14 | not given | 13.8 | 26.9 | -12.9 |
| 3 | 21 | 19.5 | 21.2 | 12.1 | -5.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -416.5 | 1 | 1.7552 / 27.5 | element 1 |
| 2 | 17.8 | 5.8 | 1.62041 / 60.4 | element 2 |
| 3 | -16.9 | d3 | air |  |
| 4 | 36.2 | 4 | 1.713 / 54 | element 3 |
| 5 | -45.9 | d5 | air | asphere |
| 6 | -39.7 | 2.5 | 1.62041 / 60.4 | element 4 |
| 7 | 15.8 | 1 | 1.7552 / 27.6 | element 5 |
| 8 | 40 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | -10.2 | 2E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.3 | mm | 0.2 | printed | Example 2, tables 2 and 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | -17.9 | mm | 0.25 | printed | Example 2, tables 2 and 5 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.2 | printed | Example 2, tables 2 and 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | -12.9 | mm | 0.25 | printed | Example 2, tables 2 and 5 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.2 | printed | Example 2, tables 2 and 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | -5.5 | mm | 0.25 | printed | Example 2, tables 2 and 5 in text.md |
| f_g1 | focal length of the first group |  | 35.0 | mm | 0.14 | printed | Example 2, table 2 in text.md |
| f_g2 | focal length of the second group |  | 29.0 | mm | 0.116 | printed | Example 2, table 2 in text.md |
| f_g3 | focal length of the third group |  | -38.0 | mm | 0.152 | printed | Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The pupil of the eye lies in front of surface 1; its distance is not printed.
- The table runs backwards, from the eye to the picture of the objective. That picture lies inside
  the eyepiece, between the second and third group, so the last distance is negative.
- The table gives the glasses of the third group the other way round: 1.75520 / 27.6 first. Then its
  focal length would be -22.7 mm. With the two exchanged it is -38.02 mm, as printed (-38.0), and
  the image places fit too.
- The printed focal lengths are rounded; the table gives values up to 0.7 percent smaller.
- The constant K of the patent is 1 for a sphere in formulas of this kind; the conic constant here
  is one less. The difference is too small to be tested.
- The table was read by an AI from the text of the patent and traced before it was taken.
