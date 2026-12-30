# Wide-angle microscope eyepiece, 10 mm, half field 41 degrees

- lens: US8928986B2/example-5
- source: US8928986B2
- example: Example 5, in text.md
- type: eyepiece
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle eyepiece by Nikon for a microscope. The picture of the objective lies inside it, behind
the second lens group.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The surfaces are in the order from the eye to the objective, so the order of the patent is turned
  round. The stop is the pupil of the eye.

## System

- Object at infinity.
- Stop: 6 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 41 degrees.
- Image plane: the paraxial focus. It lies in front of the last surface, because the last lens group
  is negative.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.45 | 0.82 | 1.761820 / 26.517 | element 1 |
| 2 | 238.3 | 3.74 | 1.729160 / 54.660 | element 2 |
| 3 | -10.91 | 0.16 | air |  |
| 4 | 302.5 | 2.72 | 1.729160 / 54.660 | element 3 |
| 5 | -25.41 | 0.14 | air | asphere |
| 6 | 17.58 | 5.3 | 1.729160 / 54.660 | element 4 |
| 7 | -31.25 | 0.83 | 1.805180 / 25.432 | element 5 |
| 8 | 117.65 | 10.23 | air |  |
| 9 | 12.88 | 2.71 | 1.589130 / 61.088 | element 6 |
| 10 | 14.8 | 2.36 | air |  |
| 11 | 79.7 | 0.69 | 1.516800 / 64.103 | element 7 |
| 12 | 9.95 | 1.82 | 1.805180 / 25.432 | element 8 |
| 13 | 17.95 | 3.95 | air |  |
| 14 | -7.34 | 0.84 | 1.720000 / 43.689 | element 9 |
| 15 | 168.1 | 3.73 | 1.755000 / 52.285 | element 10 |
| 16 | -10.89 | -16.8996 | air | to the image, which lies in front of this surface |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 5 | 0 | -5.1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
