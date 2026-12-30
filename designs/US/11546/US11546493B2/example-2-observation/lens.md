# Viewfinder of the reversed Galilean type, angular magnification 0.511

- lens: US11546493B2/example-2-observation
- source: US11546493B2
- example: Example 2, observation optical system, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A direct-view camera finder from the patent "Finder and imaging device" by FUJIFILM Corporation. It
has 4 lens elements. A minus group in front and a plus eyepiece make a small upright picture. The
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
- Stop: surface 14.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop,
  the pupil of the eye.
- Half field: 31 degrees.
- No image: the light leaves at +2, -1 and -4 diopters, as if from a point (minus) or toward a point
  (plus) at 0.5 m behind it; 1 m in front of the eye; 0.25 m in front of the eye. The last surface
  is the pupil of the eye.

| position | d7 | d9 |
|---|---|---|
| 1 | 2.4537 | 0.4146 |
| 2 | 1.4254 | 1.4429 |
| 3 | 0.3971 | 2.4712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -91.4232 | 2.1289 | 1.90070/37.05 |  |
| 2 | 19.2288 | 1.8416 | air |  |
| 3 | infinity | 7.592 | 1.70155/41.14 | half of the prism that joins the two light paths |
| 4 | infinity | 7.592 | 1.70155/41.14 | half of the prism that joins the two light paths |
| 5 | infinity | 0.273 | air |  |
| 6 | -252.4175 | 0.6561 | 1.90070/37.05 |  |
| 7 | 30.5503 | d7 | air |  |
| 8 | 22.2186 | 3.9568 | 1.90070/37.05 |  |
| 9 | -30.9248 | d9 | air |  |
| 10 | -15.4336 | 0.6365 | 1.63351/23.63 | asphere |
| 11 | -20.6954 | 0.1071 | air | asphere |
| 12 | infinity | 1 | 1.51680/64.20 | cover glass, plane-parallel plate |
| 13 | infinity | 17.5 | air |  |
| 14 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 8.376564E-04 | -8.8730427E-06 | 5.7447627E-08 | -2.4177783E-10 |
| 11 | 0 | 8.2798383E-04 | -7.3546377E-06 | 4.0704856E-08 | -1.720896E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | 2 | 1/m | 0.55 | printed | tables of the observation optical system of Example 2 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -1 | 1/m | 0.55 | printed | tables of the observation optical system of Example 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.511 |  | 0.01022 | printed | tables of the observation optical system of Example 2 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -4 | 1/m | 0.55 | printed | tables of the observation optical system of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Position 1: the table gives 2.49 diopters, +2 is printed.
- Position 2: the table gives -0.85 diopters, -1 is printed.
- Position 3: the table gives -4.24 diopters, -4 is printed.
- Field: the ray that leaves at 15.78 degrees, half of the printed apparent field of view, comes in
  at 31.0 degrees.
- Diopters: in all examples the table gives about 2.4, -0.9 and -4.3 where +2, -1 and -4 are
  printed. The patent does not say how it counts them. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
