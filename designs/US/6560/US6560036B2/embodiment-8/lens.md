# Zoom viewfinder, 0.4 to 1.54 times

- lens: US6560036B2/embodiment-8
- source: US6560036B2
- example: Embodiment 8 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type view finder". It has
7 elements and 5 aspheric surfaces and shows the scene 0.4 to 1.54 times as large as the bare eye
sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: 5 mm diameter at the stop.
- Half field: 25 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25 | 0.8702 | 2.7399 | 8.2358 |
| 2 | not given | 5.1539 | 1.2401 | 5.5131 |
| 3 | 6.1 | 6.4212 | 4.6342 | 0.7905 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.9921 | 2.9342 | 1.49241 / 57.66 | element 1 |
| 2 | -15.3233 | d2 | air | asphere |
| 3 | -14.3065 | 0.9 | 1.58423 / 30.49 | element 2 |
| 4 | 25.5407 | d4 | air | asphere |
| 5 | -7.6471 | 0.9 | 1.58423 / 30.49 | element 3 |
| 6 | 14.123 | d6 | air |  |
| 7 | 8.4441 | 3.7224 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -8.9107 | 1.4972 | air | asphere |
| 9 | 37.0838 | 15.8 | 1.52542 / 55.78 | element 5 |
| 10 | infinity | 3.072 | air |  |
| 11 | infinity | 1 | air |  |
| 12 | 26.6283 | 28 | 1.52542 / 55.78 | element 6 |
| 13 | infinity | 1.2471 | air |  |
| 14 | 17.6624 | 2.3692 | 1.49241 / 57.66 | element 7 |
| 15 | -25.3119 | 16.5 | air | asphere |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.6388 | -4.6149E-05 | 3.9432E-06 | -1.5735E-07 | 2.5394E-09 |
| 4 | -1.1448 | -1.1263E-03 | -5.4008E-06 | 3.9973E-06 | -2.2895E-07 |
| 7 | -2.8699 | -1.274E-04 | 1.8309E-05 | 8.1522E-07 | -2.1535E-08 |
| 8 | 0.5654 | 3.3078E-04 | -1.2588E-05 | 1.6935E-06 | -1.0756E-08 |
| 15 | -7.6631 | -1.7836E-05 | 1.8823E-06 | -6.1586E-08 | 1.088E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Embodiment 8 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.54 |  | 0.0154 | printed | Embodiment 8 in text.md |
| f1 | focal length | surfaces 1 to 2 | 16.8683 | mm | 0.0675 | printed | printed with the table in text.md |
| f2 | focal length | surfaces 3 to 4 | -15.5662 | mm | 0.0623 | printed | printed with the table in text.md |
| f3 | focal length | surfaces 5 to 6 | -8.3639 | mm | 0.0335 | printed | printed with the table in text.md |
| f4 | focal length | surfaces 7 to 8 | 9.4754 | mm | 0.0379 | printed | printed with the table in text.md |
| fe | focal length | surfaces 12 to 15 | 21 | mm | 0.084 | printed | printed with the table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.399, 0.774, 1.533 in the positions 1 to 3;
  the light reaches the eye with -0.90 to -0.21 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright.
- The patent calls the first group f_1 (surfaces 1 and 2), and so on. The printed focal lengths of
  all four groups and of the eyepiece (fe, 21.02) follow from the table to 4 or 5 digits.
- The patent prints d2 as 5.5961 for the strongest magnification. That gives 1.477 times and light
  that converges by 7.5 dioptres, so it is wrong. The first and the last group stand still in the
  other embodiments, so d2 + d4 + d6 is constant. With the sum of the weakest magnification
  (11.8459) d2 is 6.4212. This calculated value is used: the magnification is then 1.533, printed
  1.54.
- The sum of the spaces at the middle position is 11.9071, 0.06 more than at the weakest
  magnification. One of these numbers may be slightly wrong too.
- The table was read by an AI from the text of the patent and traced before it was taken.
