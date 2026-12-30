# Viewfinder of the reversed Galilean type, angular magnification 0.516

- lens: US11546493B2/example-1-observation
- source: US11546493B2
- example: Example 1, observation optical system, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A direct-view camera finder from the patent "Finder and imaging device" by FUJIFILM Corporation. It
has 5 lens elements. A minus group in front and a plus eyepiece make a small upright picture. The
prism between them can also show a display to the eye, see the display system of the same example.
Two lenses move to set the sight of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop,
  the pupil of the eye.
- Half field: 31 degrees.
- No image: the light leaves at +2, -1 and -4 diopters, as if from a point (minus) or toward a point
  (plus) at 0.5 m behind it; 1 m in front of the eye; 0.25 m in front of the eye. The last surface
  is the pupil of the eye.

| position | d9 | d11 |
|---|---|---|
| 1 | 2.758 | 0.402 |
| 2 | 1.6 | 1.56 |
| 3 | 0.442 | 2.718 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.90070/37.05 |  |
| 2 | 22.5571 | 1.97 | air |  |
| 3 | -44.2603 | 0.7 | 1.88300/39.22 |  |
| 4 | 88.0655 | 0.4 | air |  |
| 5 | infinity | 7.5 | 1.79952/42.22 | half of the prism that joins the two light paths |
| 6 | infinity | 7.5 | 1.79952/42.22 | half of the prism that joins the two light paths |
| 7 | infinity | 0.15 | air |  |
| 8 | 67.3216 | 0.58 | 1.98613/16.48 |  |
| 9 | 29.218 | d9 | air |  |
| 10 | 25.7876 | 3.66 | 1.95375/32.32 |  |
| 11 | -33.3649 | d11 | air |  |
| 12 | 14.3772 | 1 | 1.53389/55.98 | asphere |
| 13 | 10.493 | 1.3 | air | asphere |
| 14 | infinity | 1 | 1.49100/57.58 | cover glass, plane-parallel plate |
| 15 | infinity | 15 | air |  |
| 16 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -4.8949584E-04 | -1.5767401E-05 | 8.7483941E-07 | -1.9593181E-08 | 1.9633465E-10 | -1.2145846E-12 | 4.0950783E-14 | -8.2205764E-16 | 4.9128065E-18 |
| 13 | 0 | -5.0189826E-04 | -2.53965E-05 | 1.413682E-06 | -2.7436206E-08 | -2.0846641E-10 | 1.922081E-11 | -3.3544294E-13 | 2.3195722E-15 | -4.7719756E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | 2 | 1/m | 0.55 | printed | tables of the observation optical system of Example 1 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -1 | 1/m | 0.55 | printed | tables of the observation optical system of Example 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.516 |  | 0.01032 | printed | tables of the observation optical system of Example 1 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -4 | 1/m | 0.55 | printed | tables of the observation optical system of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Position 1: the table gives 2.39 diopters, +2 is printed.
- Position 2: the table gives -0.89 diopters, -1 is printed.
- Position 3: the table gives -4.31 diopters, -4 is printed.
- Field: the ray that leaves at 15.8 degrees, half of the printed apparent field of view, comes in
  at 31.0 degrees.
- Diopters: in all examples the table gives about 2.4, -0.9 and -4.3 where +2, -1 and -4 are
  printed. The patent does not say how it counts them. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
