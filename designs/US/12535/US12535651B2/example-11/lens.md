# Viewfinder eyepiece, 5 elements, 20.32 mm

- lens: US12535651B2/example-11
- source: US12535651B2
- example: Numerical Example 11, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.32
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and ten aspheric surfaces. The focal
length is 20.32 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use a pupil of 6 mm at the eye for drawings.
- Field: object heights up to 8.2.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d2 |
|---|---|---|
| 1 | 20.32 | 4.3034 |
| 2 |  | 2.8358 |
| 3 |  | 5.6487 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | 5030.366 | 6.5 | 1.6355 / 23.89 | element 1, asphere |
| 4 | -34.7355 | 0.3 | air | asphere |
| 5 | 10000 | 6.3 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -13.5 | 3.6377 | air | asphere |
| 7 | -6.927 | 2.2 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -109.4637 | 0.535 | air | asphere |
| 9 | 122.1658 | 5.8883 | 1.535 / 55.73 | element 4, asphere |
| 10 | -12.431 | 0.3 | air | asphere |
| 11 | -4981.262 | 3.235 | 1.76802 / 49.24 | element 5, asphere |
| 12 | -50.32487 | 25 | air | asphere |
| 13 | infinity | -999.2827 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -7.4158E-05 | -5.1805E-06 | 7.5479E-08 | -2.1291E-10 | -4.8097E-13 |
| 4 | 0 | 1.1392E-04 | -1.2502E-06 | -3.4113E-09 | 9.144E-11 | -2.6647E-13 |
| 5 | 0 | 6.3641E-05 | -2.7121E-07 | 0 | 0 | 0 |
| 6 | -5.0748 | -1.9458E-04 | 2.0358E-06 | -9.4465E-09 | 1.4442E-11 | 0 |
| 7 | -0.83287 | 4.882E-04 | -3.1467E-06 | 7.2757E-09 | 3.5354E-11 | -2.0252E-13 |
| 8 | 0 | -1.7006E-05 | -1.3862E-07 | 2.7469E-09 | -1.5196E-11 | 2.7659E-14 |
| 9 | 0 | -1.9082E-04 | 1.5627E-06 | -9.7402E-09 | 4.6412E-11 | -9.2047E-14 |
| 10 | -0.32006 | 2.1129E-04 | -1.3512E-06 | 3.644E-09 | 1.1973E-11 | -2.9096E-14 |
| 11 | 0 | -5.8969E-05 | 9.5717E-08 | -2.0808E-10 | 2.1642E-12 | 0 |
| 12 | -7.7217 | -1.3369E-04 | 9.6671E-07 | -5.032E-09 | 1.1003E-11 | 3.3478E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.32 | mm | 0.02 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.28 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.3 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
