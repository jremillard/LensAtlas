# Zoom eyepiece, 5 elements, 8.35 to 16.7 mm, example 3

- lens: US5734509A/example-3
- source: US5734509A
- example: Example 3, tables 3 and 5 in text.md
- type: zoom eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.35 to 16.7
- half_field_deg: 25 to 20
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece with a variable focal length for telescopes and binoculars by Nikon, from the patent
"Zoom lens system". The eye stays in its place while two groups move in opposite directions. The
picture of the objective lies between them. The single lens in the middle has one aspheric face
against the distortion. It is made of plastic.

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
| 1 | 8.35 | 25 | 2.4 | 36.9 | -13.6 |
| 2 | 11.8 | not given | 11 | 25.6 | -11 |
| 3 | 16.7 | 20 | 18 | 15.2 | -7.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.6 | 1 | 1.79504 / 28.6 | element 1 |
| 2 | 17 | 7 | 1.62041 / 60.4 | element 2 |
| 3 | -22.2 | d3 | air |  |
| 4 | 24.1 | 6 | 1.49108 / 57.6 | element 3 |
| 5 | -29.4 | d5 | air | asphere |
| 6 | -49.2 | 1 | 1.713 / 54 | element 4 |
| 7 | 10.8 | 2.4 | 1.80518 / 25.4 | element 5 |
| 8 | 25.7 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 5 | -10.7 | 1E-05 | -4E-08 | -5E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.35 | mm | 0.04 | printed | Example 3, tables 3 and 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | -13.6 | mm | 0.25 | printed | Example 3, tables 3 and 5 in text.md |
| f_2 | focal length | position 2 | 11.8 | mm | 0.04 | printed | Example 3, tables 3 and 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | -11 | mm | 0.25 | printed | Example 3, tables 3 and 5 in text.md |
| f_3 | focal length | position 3 | 16.7 | mm | 0.04 | printed | Example 3, tables 3 and 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | -7.6 | mm | 0.25 | printed | Example 3, tables 3 and 5 in text.md |
| f_g1 | focal length of the first group |  | 34.0 | mm | 0.136 | printed | Example 3, table 3 in text.md |
| f_g2 | focal length of the second group |  | 28.0 | mm | 0.112 | printed | Example 3, table 3 in text.md |
| f_g3 | focal length of the third group |  | -26.5 | mm | 0.106 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The pupil of the eye lies in front of surface 1; its distance is not printed.
- The table runs backwards, from the eye to the picture of the objective. That picture lies inside
  the eyepiece, between the second and third group, so the last distance is negative.
- The table gives the Abbe numbers of the third group as 25.4 for the index 1.71300 and 54.0 for
  1.80518. There are no such glasses; the same glass 1.71300 has 54.0 in the second group. The two
  are exchanged here.
- The table heads the focal length "2f = 8.35 mm to 16.7 mm" though the columns below use f; the
  lens gives f.
- The constant K of the patent is 1 for a sphere in formulas of this kind; the conic constant here
  is one less. The difference is too small to be tested.
- The table was read by an AI from the text of the patent and traced before it was taken.
