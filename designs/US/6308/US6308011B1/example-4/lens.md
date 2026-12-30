# Zoom lens, 7 elements, 5.3 to 15.48 mm, f/2.82

- lens: US6308011B1/example-4
- source: US6308011B1
- example: Numerical example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.48
- f_number: 2.82
- half_field_deg: 32.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 7 elements with 2 aspheric surfaces. The focal length is 5.3 to 15.48 mm at
f/2.82, with a half field of 32.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.3 | 2.82 | 32.05 | 16.6 | 2.92 | 4.057225 |
| 2 | 12.02 | not given | not given | 4.37 | 12.49 | 4.065263 |
| 3 | 15.48 | not given | not given | 2.21 | 17.42 | 4.074549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.265 | 1.4 | 1.6935 / 53.2 |  |
| 2 | 7.191 | 1.5 | air | asphere |
| 3 | 18.988 | 0.8 | 1.83481 / 42.7 |  |
| 4 | 6.398 | 1.52 | air |  |
| 5 | 8.26 | 2.2 | 1.84666 / 23.8 |  |
| 6 | 16.484 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 6.755 | 3.63 | 1.834 / 37.2 |  |
| 9 | -35.118 | 0.14 | air |  |
| 10 | -15.971 | 1.9 | 1.84666 / 23.8 |  |
| 11 | 6.476 | 1.13 | air |  |
| 12 | 8.623 | 2 | 1.6935 / 53.2 |  |
| 13 | -40.991 | d13 | air | asphere |
| 14 | 11.763 | 1.4 | 1.51823 / 58.9 |  |
| 15 | 79.007 | 0.65 | air |  |
| 16 | infinity | 3.44 | 1.51633 / 64.2 | filter or cover glass |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.298105 | -1.53388E-04 | -6.35996E-07 | -8.48145E-08 | -6.59415E-10 |
| 13 | -56.7479 | 5.12602E-04 | 1.80615E-07 | 2.84359E-06 | -1.39202E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | lens table of numerical example 4 in text.md |
| f_2 | focal length | position 2 | 12.02 | mm | 0.0481 | printed | lens table of numerical example 4 in text.md |
| f_3 | focal length | position 3 | 15.48 | mm | 0.0619 | printed | lens table of numerical example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lost sign: `B` (A4) of surface 13 is printed as -5.12602e-4. With + as in examples 1 to 3 the
  light on the axis comes together at the short end; as printed the blur is 40 times larger.
- Aperture: the patent prints one F-number, 1:2.82, for the whole zoom range. At the middle and the
  long end no light would get through the edge of such a wide beam, so the number is taken for the
  short end only.
- The table was read by an AI from the text of the patent and traced before it was taken.
