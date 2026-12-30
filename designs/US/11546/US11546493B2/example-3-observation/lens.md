# Viewfinder of the reversed Galilean type, angular magnification 0.508

- lens: US11546493B2/example-3-observation
- source: US11546493B2
- example: Example 3, observation optical system, in text.md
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
| 1 | 2.4685 | 0.4089 |
| 2 | 1.4061 | 1.4713 |
| 3 | 0.3438 | 2.5336 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -91.4527 | 1 | 1.51680/64.20 |  |
| 2 | 16.2415 | 2.1653 | air |  |
| 3 | -9394.8803 | 0.7 | 1.74100/52.64 |  |
| 4 | 36.0206 | 0.9365 | air |  |
| 5 | infinity | 7.6344 | 1.70155/41.14 | half of the prism that joins the two light paths |
| 6 | infinity | 7.6344 | 1.70155/41.14 | half of the prism that joins the two light paths |
| 7 | infinity | 0.0187 | air |  |
| 8 | -228581.908 | 0.5989 | 1.89286/20.36 |  |
| 9 | 29.7673 | d9 | air |  |
| 10 | 22.724 | 3.8345 | 1.95375/32.32 |  |
| 11 | -34.4243 | d11 | air |  |
| 12 | -29.4205 | 0.6153 | 1.63351/23.63 | asphere |
| 13 | -64.505 | 0.3048 | air | asphere |
| 14 | infinity | 1 | 1.51680/64.20 | cover glass, plane-parallel plate |
| 15 | infinity | 17.5 | air |  |
| 16 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 4.5639921E-04 | -6.9757365E-06 | 4.7475882E-08 | -1.1088672E-10 |
| 13 | 0 | 4.8784631E-04 | -6.3970454E-06 | 3.193077E-08 | 5.52303E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | 2 | 1/m | 0.55 | printed | tables of the observation optical system of Example 3 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -1 | 1/m | 0.55 | printed | tables of the observation optical system of Example 3 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.508 |  | 0.01016 | printed | tables of the observation optical system of Example 3 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -4 | 1/m | 0.55 | printed | tables of the observation optical system of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Surface 13: the table prints the radius 64.5050. The display system of the same example shares
  this lens and prints -64.5050 (surface 19), which gives the printed diopters and magnification.
  The minus sign is used.
- Position 1: the table gives 2.47 diopters, +2 is printed.
- Position 2: the table gives -0.86 diopters, -1 is printed.
- Position 3: the table gives -4.26 diopters, -4 is printed.
- Field: the ray that leaves at 15.76 degrees, half of the printed apparent field of view, comes in
  at 31.0 degrees.
- Diopters: in all examples the table gives about 2.4, -0.9 and -4.3 where +2, -1 and -4 are
  printed. The patent does not say how it counts them. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
